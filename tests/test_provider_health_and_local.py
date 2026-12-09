import unittest
from pathlib import Path

from scripts.local_model_fallback import LocalEndpoint, LocalModelFallback
from scripts.provider_health_monitor import (
    HealthPolicy,
    ProbeObservation,
    ProviderHealthMonitor,
    check_probe_policy,
    synthetic_probe_descriptor,
)
from scripts.runtime_core import RuntimeCore


ROOT = Path(__file__).resolve().parents[1]


class Clock:
    def __init__(self, value=1000):
        self.value = value

    def __call__(self):
        return self.value


class ProviderHealthAndLocalTests(unittest.TestCase):
    def test_probe_descriptor_has_no_fixture_or_secret(self):
        descriptor = synthetic_probe_descriptor()
        self.assertNotIn('"ok"', descriptor["fixture_hash"])
        self.assertEqual(len(descriptor["fixture_hash"]), 64)

    def test_health_is_scoped_and_capability_mismatch_is_unknown(self):
        monitor = ProviderHealthMonitor(HealthPolicy(window_size=4), clock_ms=Clock())
        snapshot = monitor.record(
            "ollama-local/qwen3/device",
            ProbeObservation(success=True, latency_ms=40, ttft_ms=10),
            dimensions={"provider": "ollama-local", "model": "qwen3", "region": "device"},
        )
        self.assertEqual(snapshot.state, "healthy")
        mismatch = monitor.record(
            "ollama-local/qwen3/device",
            ProbeObservation(success=True, latency_ms=40, capability_ok=False),
        )
        self.assertEqual(mismatch.state, "unknown")
        self.assertEqual(mismatch.dimensions["region"], "device")

    def test_health_marks_transport_failures_down(self):
        monitor = ProviderHealthMonitor(HealthPolicy(window_size=2), clock_ms=Clock())
        monitor.record("provider/model/region", ProbeObservation(success=True, latency_ms=10))
        snapshot = monitor.record(
            "provider/model/region",
            ProbeObservation(success=False, latency_ms=5000, error_class="timeout"),
        )
        self.assertEqual(snapshot.state, "down")
        self.assertEqual(snapshot.metrics["timeout_rate"], 0.5)

    def test_restricted_remote_probe_requires_region(self):
        allowed, reason = check_probe_policy(
            endpoint="https://provider.example/v1",
            classification="regulated",
            allow_remote=True,
            endpoint_region=None,
        )
        self.assertFalse(allowed)
        self.assertIn("residency", reason)

    def test_offline_local_eligibility_requires_effective_capacity(self):
        fallback = LocalModelFallback(
            LocalEndpoint(
                id="ollama-main",
                kind="ollama",
                base_url="http://127.0.0.1:11434",
                allowed_models=["qwen3:8b"],
                data_residency="device",
                allow_remote_network=False,
                allowlisted=True,
            ),
            profile="offline",
        )
        observed = {
            "loaded_model": "qwen3:8b",
            "model_revision": "sha256:test",
            "verified_capabilities": ["structured_output"],
            "exports_telemetry": False,
            "logs_content": False,
            "capacity_ok": True,
            "quality_score": 0.82,
            "queue_depth": 0,
        }
        decision = fallback.eligibility(
            model="qwen3:8b",
            required_capabilities=["structured_output"],
            observed=observed,
        )
        self.assertEqual(decision["status"], "eligible")
        result = fallback.run(
            model="qwen3:8b",
            request={"request_id": "r-local", "content": "sensitive"},
            required_capabilities=["structured_output"],
            observed=observed,
            runner=lambda model, request: {"ok": True},
        )
        self.assertEqual(result["status"], "completed")
        self.assertNotIn("content", result)
        self.assertFalse(result["payload_persisted"])

    def test_offline_profile_routes_to_local_and_is_reported_by_doctor(self):
        runtime = RuntimeCore(ROOT)
        result = runtime.plan("trabajo offline con salida estructurada", profile_name="offline")
        self.assertEqual(result["profile"]["allow_remote_models"], False)
        self.assertEqual(result["provider"]["name"], "local")
        doctor = runtime.doctor()
        names = {item["name"] for item in doctor["checks"]}
        self.assertIn("provider-health-monitor", names)
        self.assertIn("local-model-fallback", names)


if __name__ == "__main__":
    unittest.main()
