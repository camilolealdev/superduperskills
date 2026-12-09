#!/usr/bin/env python3
"""Provider-neutral model policy routing.

The router only evaluates declared candidate metadata. It never calls a model,
reads credentials, or treats missing operational data as a positive signal.
"""

from __future__ import annotations

from typing import Any, Dict, Iterable, List, Mapping, Optional, Sequence, Tuple


QUALITY_FLOORS = {"standard": 0.60, "high": 0.80, "critical": 0.90}
SENSITIVE_CLASSES = {"confidential", "personal", "regulated", "secret"}


def _nested(value: Mapping[str, Any], *keys: str, default: Any = None) -> Any:
    current: Any = value
    for key in keys:
        if not isinstance(current, Mapping):
            return default
        current = current.get(key)
    return default if current is None else current


def _number(value: Any) -> Optional[float]:
    try:
        return None if value is None else float(value)
    except (TypeError, ValueError):
        return None


def _clamp(value: float) -> float:
    return max(0.0, min(1.0, value))


def _capability_status(candidate: Mapping[str, Any], name: str) -> str:
    aliases = {
        "text": ("text", "text_input"),
        "structured_output": ("structured_output",),
        "tool_calling": ("tool_calling",),
        "vision": ("vision",),
        "audio_input_or_output": ("audio_input_or_output", "audio_input", "audio_output"),
    }
    capabilities = candidate.get("capabilities", {})
    if isinstance(capabilities, Sequence) and not isinstance(capabilities, (str, bytes)):
        return "verified" if name in capabilities else "unsupported"
    if not isinstance(capabilities, Mapping):
        return "unknown"
    for alias in aliases.get(name, (name,)):
        if alias not in capabilities:
            continue
        value = capabilities[alias]
        if isinstance(value, Mapping):
            return str(value.get("status", "unknown")).lower()
        if value is True:
            return "verified"
        if value is False:
            return "unsupported"
        return str(value).lower()
    return "unknown"


def _candidate_id(candidate: Mapping[str, Any]) -> str:
    value = candidate.get("id")
    if value:
        return str(value)
    provider = candidate.get("provider_id", candidate.get("provider", "unknown"))
    model = candidate.get("model_id", candidate.get("model", "unknown"))
    endpoint = candidate.get("endpoint_id", candidate.get("endpoint", "default"))
    return f"{provider}/{model}/{endpoint}"


class ModelPolicyRouter:
    """Apply hard policy gates, then rank the remaining candidates."""

    def __init__(self, policy: Optional[Mapping[str, Any]] = None) -> None:
        self.policy = dict(policy or {})

    def _gates(self, request: Mapping[str, Any], candidate: Mapping[str, Any]) -> List[Tuple[str, str]]:
        failures: List[Tuple[str, str]] = []
        policy = self.policy
        candidate_id = _candidate_id(candidate)
        if candidate.get("enabled", True) is not True:
            failures.append(("disabled", "candidate is disabled"))

        required = list(request.get("required_capabilities", []))
        require_verified = bool(policy.get("require_verified_capabilities", True))
        for capability in required:
            status = _capability_status(candidate, str(capability))
            if status == "unsupported":
                failures.append(("capability", f"{capability} is unsupported"))
            elif status == "unknown" and require_verified:
                failures.append(("capability", f"{capability} is unknown"))
            elif status not in {"verified", "declared", "supported", "true"} and require_verified:
                failures.append(("capability", f"{capability} status is {status}"))

        privacy_class = str(request.get("privacy_class", "public"))
        candidate_policy = candidate.get("policy", {})
        if not isinstance(candidate_policy, Mapping):
            candidate_policy = {}
        is_remote = bool(candidate.get("is_remote", candidate.get("data_residency") not in {"local", "localhost"}))
        allowed_classes = candidate.get("data_classifications_allowed", candidate_policy.get("data_classifications_allowed"))
        if privacy_class in SENSITIVE_CLASSES and is_remote and policy.get("sensitive_data_remote") == "deny":
            failures.append(("privacy", "sensitive data cannot be sent to a remote candidate"))
        if privacy_class != "public" and isinstance(allowed_classes, Sequence) and privacy_class not in allowed_classes:
            failures.append(("privacy", f"candidate does not allow {privacy_class} data"))
        if privacy_class != "public" and allowed_classes is None and policy.get("require_privacy_evidence", True):
            failures.append(("privacy", "data classification allowance is unknown"))
        if request.get("allow_remote") is False and is_remote:
            failures.append(("residency", "remote candidate is forbidden by request"))
        allowed_regions = list(request.get("allowed_regions", []))
        region = candidate.get("region", _nested(candidate, "policy", "region"))
        if allowed_regions and region not in allowed_regions:
            failures.append(("residency", "candidate region is not allowed"))

        health = candidate.get("health", {})
        health_state = _nested(candidate, "availability", "state", default=None)
        if isinstance(health, Mapping):
            health_state = health.get("state", health_state)
        if str(health_state or "unknown").lower() in {"down", "unhealthy", "rate_limited"}:
            failures.append(("health", f"candidate health is {health_state}"))
        if str(candidate.get("circuit_state", "closed")).lower() == "open":
            failures.append(("circuit", "circuit breaker is open"))

        side_effects = str(request.get("side_effect_class", "none"))
        if side_effects != "none" and not request.get("side_effect_approved", False):
            failures.append(("authorization", "side effect approval is required"))
        if side_effects != "none" and request.get("idempotency_required", True):
            supports_idempotency = candidate.get("supports_idempotency", _nested(candidate, "capabilities", "idempotency"))
            if supports_idempotency is not True:
                failures.append(("idempotency", "candidate does not declare idempotency support"))

        budgets = request.get("budgets", {})
        economics = candidate.get("economics", {})
        latency = candidate.get("latency", {})
        max_cost = _number(_nested(budgets, "max_cost", "amount"))
        cost = _number(candidate.get("cost_per_task", _nested(economics, "cost_per_task")))
        if max_cost is not None and cost is None and policy.get("require_known_cost", False):
            failures.append(("budget", "candidate cost is unknown"))
        if max_cost is not None and cost is not None and cost > max_cost:
            failures.append(("budget", f"estimated cost {cost} exceeds {max_cost}"))
        max_latency = _number(budgets.get("max_latency_ms"))
        p95 = _number(candidate.get("p95_ms", _nested(latency, "p95_ms")))
        if max_latency is not None and p95 is None and policy.get("require_known_latency", False):
            failures.append(("budget", "candidate latency is unknown"))
        if max_latency is not None and p95 is not None and p95 > max_latency:
            failures.append(("budget", f"p95 latency {p95} exceeds {max_latency}"))
        quality = _number(candidate.get("quality_score"))
        quality_floor = QUALITY_FLOORS.get(str(request.get("quality_floor", "standard")), 0.60)
        quality_floor = max(quality_floor, _number(policy.get("min_quality_score")) or 0.0)
        if quality is None and policy.get("require_quality_evidence", False):
            failures.append(("quality", "quality score is unknown"))
        if quality is not None and quality < quality_floor:
            failures.append(("quality", f"quality {quality} is below {quality_floor}"))
        return failures

    def _score(self, request: Mapping[str, Any], candidate: Mapping[str, Any]) -> Tuple[float, Dict[str, Any]]:
        weights = dict(self.policy.get("weights", {}))
        defaults = {"quality": 0.40, "capability_fit": 0.25, "latency": 0.15, "cost": 0.10, "reliability": 0.10}
        for key, value in defaults.items():
            weights.setdefault(key, value)
        total = sum(max(0.0, float(value)) for value in weights.values()) or 1.0
        weights = {key: max(0.0, float(value)) / total for key, value in weights.items()}

        required = list(request.get("required_capabilities", []))
        matched = sum(1 for item in required if _capability_status(candidate, str(item)) in {"verified", "declared", "supported", "true"})
        capability_fit = 1.0 if not required else matched / len(required)
        quality = _number(candidate.get("quality_score")) or 0.0
        budgets = request.get("budgets", {})
        p95 = _number(candidate.get("p95_ms", _nested(candidate, "latency", "p95_ms")))
        max_latency = _number(budgets.get("max_latency_ms"))
        latency_score = 0.5 if p95 is None or max_latency in (None, 0) else _clamp(1.0 - (p95 / max_latency))
        cost = _number(candidate.get("cost_per_task", _nested(candidate, "economics", "cost_per_task")))
        max_cost = _number(_nested(budgets, "max_cost", "amount"))
        cost_score = 0.5 if cost is None or max_cost in (None, 0) else _clamp(1.0 - (cost / max_cost))
        reliability = _number(candidate.get("reliability_score"))
        reliability = 0.5 if reliability is None else _clamp(reliability)
        breakdown = {
            "quality": _clamp(quality),
            "capability_fit": capability_fit,
            "latency": latency_score,
            "cost": cost_score,
            "reliability": reliability,
        }
        score = sum(weights.get(key, 0.0) * value for key, value in breakdown.items())
        return score, {"weights": weights, "metrics": breakdown}

    def route(self, request: Mapping[str, Any], candidates: Iterable[Mapping[str, Any]]) -> Dict[str, Any]:
        request_id = str(request.get("request_id", "unassigned"))
        eligible: List[Dict[str, Any]] = []
        rejected: List[Dict[str, Any]] = []
        for raw in candidates:
            candidate = dict(raw)
            candidate_id = _candidate_id(candidate)
            failures = self._gates(request, candidate)
            if failures:
                rejected.append({"id": candidate_id, "passed_gates": False, "failed_gates": [item[0] for item in failures], "reasons": [item[1] for item in failures]})
                continue
            score, scoring = self._score(request, candidate)
            eligible.append({"id": candidate_id, "candidate": candidate, "passed_gates": True, "score": round(score, 6), "confidence": "declared", "scoring": scoring})
        eligible.sort(key=lambda item: (-item["score"], item["id"]))
        selected = eligible[0] if eligible else None
        return {
            "decision": "route" if selected else "deny",
            "request_id": request_id,
            "selected": selected["candidate"] if selected else None,
            "eligible_candidates": [{key: item[key] for key in ("id", "passed_gates", "score", "confidence", "scoring")} for item in eligible],
            "ordered_candidates": [item["candidate"] for item in eligible],
            "rejected_candidates": rejected,
            "policy_id": request.get("policy_id", self.policy.get("id", "default")),
            "budget": dict(request.get("budgets", {})),
            "privacy": {"classification": request.get("privacy_class", "public"), "remote_allowed": request.get("allow_remote", True), "regions": list(request.get("allowed_regions", []))},
            "fallback_plan": request.get("fallback_policy_id", "default-cascade"),
        }
