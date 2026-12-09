"""Provider-neutral health monitoring primitives.

This module deliberately does not open sockets or read credentials. Callers
inject a bounded synthetic probe and submit its redacted observation here.
"""

from __future__ import annotations

import hashlib
import time
from collections import deque
from dataclasses import dataclass
from typing import Any, Callable, Deque, Dict, Iterable, List, Optional, Sequence, Tuple


HEALTH_STATES = {"healthy", "degraded", "down", "policy_blocked", "unknown"}


@dataclass(frozen=True)
class HealthPolicy:
    timeout_ms: int = 5_000
    active_probe_interval_ms: int = 60_000
    freshness_ms: int = 300_000
    latency_slo_p95_ms: int = 10_000
    error_ratio_degraded: float = 0.10
    error_ratio_down: float = 0.50
    window_size: int = 20
    max_probe_cost: float = 0.001


@dataclass(frozen=True)
class ProbeObservation:
    success: bool
    latency_ms: float
    ttft_ms: Optional[float] = None
    error_class: Optional[str] = None
    status_code: Optional[int] = None
    schema_valid: bool = True
    capability_ok: bool = True
    policy_allowed: bool = True
    cost: float = 0.0
    quota_remaining: Optional[float] = None
    resource: Optional[Dict[str, Any]] = None


@dataclass
class HealthSnapshot:
    key: str
    state: str
    reason: str
    checked_at_ms: int
    expires_at_ms: int
    dimensions: Dict[str, Any]
    metrics: Dict[str, Any]
    next_probe_at_ms: int

    def __post_init__(self) -> None:
        if self.state not in HEALTH_STATES:
            raise ValueError("unknown health state: %s" % self.state)

    def is_fresh(self, now_ms: int) -> bool:
        return now_ms <= self.expires_at_ms

    def as_dict(self) -> Dict[str, Any]:
        return {
            "key": self.key,
            "state": self.state,
            "reason": self.reason,
            "checked_at_ms": self.checked_at_ms,
            "expires_at_ms": self.expires_at_ms,
            "dimensions": dict(self.dimensions),
            "metrics": dict(self.metrics),
            "next_probe_at_ms": self.next_probe_at_ms,
        }


def synthetic_probe_descriptor(policy: Optional[HealthPolicy] = None) -> Dict[str, Any]:
    """Describe the fixed no-user-data probe without returning its payload."""

    policy = policy or HealthPolicy()
    fixture = '{"ok":true}'
    return {
        "fixture_hash": hashlib.sha256(fixture.encode("utf-8")).hexdigest(),
        "response_contract": "exact-json-object",
        "timeout_ms": policy.timeout_ms,
        "side_effects": "none",
    }


def check_probe_policy(
    *,
    endpoint: str,
    classification: str,
    allow_remote: bool,
    endpoint_region: Optional[str],
    allowed_regions: Sequence[str] = (),
    local: bool = False,
) -> Tuple[bool, str]:
    """Apply the privacy and residency gate before a remote probe."""

    if not allow_remote and not local:
        return False, "remote probes disabled by policy"
    if not local and not endpoint.lower().startswith("https://"):
        return False, "remote endpoint must use HTTPS"
    if allowed_regions and endpoint_region not in set(allowed_regions):
        return False, "endpoint region is outside the allowed residency boundary"
    if classification in {"confidential", "personal", "regulated", "secret"} and not endpoint_region:
        return False, "residency is unknown for restricted data"
    return True, "allowed"


class ProviderHealthMonitor:
    """Aggregate bounded observations into scoped, expiring health snapshots."""

    def __init__(self, policy: Optional[HealthPolicy] = None, clock_ms: Optional[Callable[[], int]] = None) -> None:
        self.policy = policy or HealthPolicy()
        self._clock_ms = clock_ms or (lambda: int(time.time() * 1000))
        self._samples: Dict[str, Deque[ProbeObservation]] = {}
        self._dimensions: Dict[str, Dict[str, Any]] = {}

    def record(
        self,
        key: str,
        observation: ProbeObservation,
        *,
        dimensions: Optional[Dict[str, Any]] = None,
    ) -> HealthSnapshot:
        now = self._clock_ms()
        samples = self._samples.setdefault(key, deque(maxlen=self.policy.window_size))
        if dimensions:
            self._dimensions[key] = dict(dimensions)
        samples.append(observation)
        count = len(samples)
        failures = sum(1 for item in samples if not item.success)
        error_ratio = failures / float(count or 1)
        latencies = sorted(item.latency_ms for item in samples)
        p50 = _percentile(latencies, 0.50)
        p95 = _percentile(latencies, 0.95)
        mismatch = any(not item.capability_ok for item in samples)
        if not observation.policy_allowed:
            state, reason = "policy_blocked", "probe denied by privacy or residency policy"
        elif mismatch:
            state, reason = "unknown", "declared capability does not match observation"
        elif error_ratio >= self.policy.error_ratio_down:
            state, reason = "down", "error ratio exceeded down threshold"
        elif error_ratio >= self.policy.error_ratio_degraded:
            state, reason = "degraded", "error ratio exceeded degraded threshold"
        elif p95 is not None and p95 > self.policy.latency_slo_p95_ms:
            state, reason = "degraded", "p95 latency exceeded SLO"
        elif not observation.success:
            state, reason = "degraded", observation.error_class or "probe failed"
        else:
            state, reason = "healthy", "synthetic contract probe passed"
        metrics = {
            "sample_count": count,
            "error_ratio": round(error_ratio, 4),
            "p50_latency_ms": p50,
            "p95_latency_ms": p95,
            "time_to_first_token_ms": _mean(item.ttft_ms for item in samples),
            "timeout_rate": _error_ratio(samples, "timeout"),
            "rate_limit_rate": _error_ratio(samples, "429"),
            "schema_failure_rate": sum(not item.schema_valid for item in samples) / float(count or 1),
            "capability_mismatch_rate": sum(not item.capability_ok for item in samples) / float(count or 1),
            "probe_cost": round(sum(item.cost for item in samples), 8),
            "quota_remaining": observation.quota_remaining,
            "resource": dict(observation.resource or {}),
        }
        return HealthSnapshot(
            key=key,
            state=state,
            reason=reason,
            checked_at_ms=now,
            expires_at_ms=now + self.policy.freshness_ms,
            dimensions=dict(self._dimensions.get(key, {})),
            metrics=metrics,
            next_probe_at_ms=now + self.policy.active_probe_interval_ms,
        )


def _percentile(values: Sequence[float], fraction: float) -> Optional[float]:
    if not values:
        return None
    index = min(len(values) - 1, max(0, int(round((len(values) - 1) * fraction))))
    return round(float(values[index]), 2)


def _mean(values: Iterable[Optional[float]]) -> Optional[float]:
    present = [float(value) for value in values if value is not None]
    return round(sum(present) / len(present), 2) if present else None


def _error_ratio(samples: Iterable[ProbeObservation], error_class: str) -> float:
    items = list(samples)
    return round(sum(item.error_class == error_class for item in items) / float(len(items) or 1), 4)
