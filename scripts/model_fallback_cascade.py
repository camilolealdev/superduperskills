#!/usr/bin/env python3
"""Provider-neutral retries, fallback and circuit breaking.

The cascade receives an adapter callable. It does not know a vendor protocol
and never retries an ambiguous external side effect blindly.
"""

from __future__ import annotations

import time
from typing import Any, Callable, Dict, List, Mapping, Optional


RETRYABLE = {"timeout", "transport", "rate_limit", "transient_5xx", "unavailable", "overloaded"}
AMBIGUOUS = {"unknown_outcome", "timeout_after_acceptance", "disconnect_after_tool_call"}
PERMANENT = {"invalid_request", "schema_failure", "policy_violation", "authorization_denied", "capability_mismatch", "user_cancelled"}


def _error_class(error: BaseException) -> str:
    value = getattr(error, "error_class", None) or getattr(error, "code", None) or (str(error) if str(error) else "transient_5xx")
    return str(value).lower().replace(" ", "_")


class CircuitBreaker:
    def __init__(self, failure_threshold: int = 5, cooldown_seconds: float = 30.0, probe_limit: int = 1, clock: Callable[[], float] = time.monotonic) -> None:
        self.failure_threshold = failure_threshold
        self.cooldown_seconds = cooldown_seconds
        self.probe_limit = probe_limit
        self.clock = clock
        self._states: Dict[str, Dict[str, Any]] = {}

    def allow(self, candidate_id: str) -> bool:
        state = self._states.setdefault(candidate_id, {"state": "closed", "failures": 0, "opened_at": 0.0, "probes": 0})
        if state["state"] == "closed":
            return True
        if state["state"] == "open" and self.clock() - state["opened_at"] >= self.cooldown_seconds:
            state["state"] = "half_open"
            state["probes"] = 0
        if state["state"] == "half_open" and state["probes"] < self.probe_limit:
            state["probes"] += 1
            return True
        return False

    def success(self, candidate_id: str) -> None:
        self._states[candidate_id] = {"state": "closed", "failures": 0, "opened_at": 0.0, "probes": 0}

    def failure(self, candidate_id: str, error_class: str) -> None:
        if error_class not in RETRYABLE and error_class not in AMBIGUOUS:
            return
        state = self._states.setdefault(candidate_id, {"state": "closed", "failures": 0, "opened_at": 0.0, "probes": 0})
        state["failures"] += 1
        if state["failures"] >= self.failure_threshold:
            state["state"] = "open"
            state["opened_at"] = self.clock()

    def snapshot(self) -> Dict[str, Dict[str, Any]]:
        return {key: dict(value) for key, value in self._states.items()}


class ModelFallbackCascade:
    def __init__(self, policy: Optional[Mapping[str, Any]] = None, circuit_breaker: Optional[CircuitBreaker] = None, sleep: Callable[[float], None] = time.sleep) -> None:
        self.policy = dict(policy or {})
        retry = self.policy.get("retry", {})
        self.max_attempts_per_candidate = int(retry.get("max_attempts_per_candidate", 2))
        self.max_total_attempts = int(retry.get("max_total_attempts", 4))
        self.base_backoff_ms = float(retry.get("base_ms", retry.get("backoff", {}).get("base_ms", 250)))
        self.max_backoff_ms = float(retry.get("max_ms", retry.get("backoff", {}).get("max_ms", 5000)))
        self.circuit_breaker = circuit_breaker or CircuitBreaker()
        self.sleep = sleep

    def execute(self, request: Mapping[str, Any], candidates: List[Mapping[str, Any]], invoke: Callable[[Mapping[str, Any], Mapping[str, Any]], Any]) -> Dict[str, Any]:
        request_id = str(request.get("request_id", "unassigned"))
        side_effect = str(request.get("side_effect_class", "none"))
        idempotency_key = request.get("idempotency_key")
        if side_effect != "none" and not request.get("side_effect_approved", False):
            return {"status": "blocked", "reason": "side_effect_approval_required", "request_id": request_id, "attempts": []}
        if side_effect != "none" and not idempotency_key:
            return {"status": "blocked", "reason": "idempotency_key_required", "request_id": request_id, "attempts": []}
        attempts: List[Dict[str, Any]] = []
        total_attempts = 0
        fallback_count = 0
        for candidate in candidates:
            candidate_id = str(candidate.get("id", candidate.get("model_id", candidate.get("provider_id", "unknown"))))
            if request.get("allow_remote") is False and candidate.get("is_remote", False):
                attempts.append({"candidate_id": candidate_id, "outcome": "skipped", "error_class": "residency_boundary"})
                fallback_count += 1
                continue
            if side_effect != "none" and candidate.get("supports_idempotency") is not True:
                attempts.append({"candidate_id": candidate_id, "outcome": "skipped", "error_class": "idempotency_unsupported"})
                fallback_count += 1
                continue
            if not self.circuit_breaker.allow(candidate_id):
                attempts.append({"candidate_id": candidate_id, "outcome": "skipped", "error_class": "circuit_open"})
                fallback_count += 1
                continue
            retry_index = 0
            while retry_index < self.max_attempts_per_candidate and total_attempts < self.max_total_attempts:
                total_attempts += 1
                attempt = {"candidate_id": candidate_id, "request_id": request_id, "attempt_id": f"{request_id}:{total_attempts}", "sequence": total_attempts, "retry_index": retry_index}
                if idempotency_key:
                    attempt["idempotency_key"] = idempotency_key
                try:
                    result = invoke(candidate, attempt)
                    if isinstance(result, Mapping) and result.get("status") == "error":
                        error_class = str(result.get("error_class", "transient_5xx"))
                        raise RuntimeError(error_class)
                    self.circuit_breaker.success(candidate_id)
                    attempt["outcome"] = "success"
                    attempts.append(attempt)
                    return {"status": "succeeded", "request_id": request_id, "result": result, "attempts": attempts, "fallback_count": fallback_count, "retries": retry_index}
                except Exception as error:  # adapter errors are intentionally normalized here
                    error_class = _error_class(error)
                    attempt.update({"outcome": "ambiguous" if error_class in AMBIGUOUS else "failure", "error_class": error_class})
                    attempts.append(attempt)
                    self.circuit_breaker.failure(candidate_id, error_class)
                    if error_class in AMBIGUOUS:
                        return {"status": "needs_reconciliation", "request_id": request_id, "reason": error_class, "attempts": attempts, "fallback_count": fallback_count}
                    if error_class in RETRYABLE and retry_index + 1 < self.max_attempts_per_candidate and total_attempts < self.max_total_attempts:
                        delay_ms = min(self.max_backoff_ms, self.base_backoff_ms * (2 ** retry_index))
                        self.sleep(delay_ms / 1000.0)
                        retry_index += 1
                        continue
                    break
            fallback_count += 1
            if total_attempts >= self.max_total_attempts:
                break
        return {"status": "exhausted", "request_id": request_id, "attempts": attempts, "fallback_count": fallback_count, "retries": max(0, total_attempts - len(candidates))}
