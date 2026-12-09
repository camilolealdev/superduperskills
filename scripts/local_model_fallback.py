"""Eligibility and execution boundary for Ollama/vLLM local fallback."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable, Dict, Optional, Sequence, Set


@dataclass(frozen=True)
class LocalEndpoint:
    id: str
    kind: str
    base_url: str
    allowed_models: Sequence[str]
    data_residency: str = "unknown"
    allow_remote_network: bool = False
    max_concurrency: Optional[int] = None
    allowlisted: bool = False


class LocalModelFallback:
    """Fail-closed local eligibility gate; provider calls are injected."""

    def __init__(self, endpoint: LocalEndpoint, *, profile: str = "private") -> None:
        self.endpoint = endpoint
        self.profile = profile

    def eligibility(
        self,
        *,
        model: str,
        required_capabilities: Sequence[str],
        observed: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        observed = observed or {}
        reasons = []
        if self.endpoint.kind not in {"ollama", "vllm"}:
            reasons.append("endpoint kind is not ollama or vllm")
        if not self.endpoint.allowlisted:
            reasons.append("endpoint is not allowlisted")
        if model not in set(self.endpoint.allowed_models):
            reasons.append("model is not allowlisted")
        if observed.get("loaded_model") != model:
            reasons.append("actual loaded model is unknown or different")
        if not observed.get("model_revision"):
            reasons.append("model revision is unknown")
        verified: Set[str] = set(observed.get("verified_capabilities", []))
        missing = sorted(set(required_capabilities) - verified)
        if missing:
            reasons.append("required capabilities are unverified: " + ", ".join(missing))
        if observed.get("exports_telemetry", True):
            reasons.append("telemetry/export is not disabled")
        if observed.get("logs_content", True):
            reasons.append("content logging is not disabled")
        if self.profile == "offline" and self.endpoint.allow_remote_network:
            reasons.append("offline profile forbids remote network access")
        if observed.get("capacity_ok") is not True:
            reasons.append("effective capacity is unknown or insufficient")
        quality_score = observed.get("quality_score")
        if self.profile == "private" and (quality_score is None or float(quality_score) < 0.70):
            reasons.append("quality score is below private profile threshold")
        blocked = any("offline" in reason for reason in reasons)
        return {
            "status": "eligible" if not reasons else ("policy_blocked" if blocked else "local_fallback_unverified"),
            "endpoint": self.endpoint.id,
            "kind": self.endpoint.kind,
            "model": model,
            "model_revision": observed.get("model_revision"),
            "missing_capabilities": missing,
            "reasons": reasons,
            "resource_snapshot": {
                key: observed.get(key)
                for key in ("memory_available", "gpu_utilization", "cpu_utilization", "queue_depth", "concurrency")
            },
        }

    def run(
        self,
        *,
        model: str,
        request: Dict[str, Any],
        required_capabilities: Sequence[str],
        observed: Dict[str, Any],
        runner: Callable[[str, Dict[str, Any]], Any],
    ) -> Dict[str, Any]:
        decision = self.eligibility(model=model, required_capabilities=required_capabilities, observed=observed)
        if decision["status"] != "eligible":
            return {"status": "blocked", "reason": decision["status"], "decision": decision, "payload_persisted": False}
        result = runner(model, request)
        return {
            "status": "completed",
            "endpoint": self.endpoint.id,
            "kind": self.endpoint.kind,
            "model": model,
            "model_revision": observed.get("model_revision"),
            "result": result,
            "limitations": ["local model quality and capacity were measured at eligibility time"],
            "payload_persisted": False,
        }
