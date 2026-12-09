import unittest
from pathlib import Path

from scripts.runtime_core import CapabilityRegistry, RuntimeCore, estimate_tokens, parse_frontmatter
from scripts.model_fallback_cascade import CircuitBreaker, ModelFallbackCascade
from scripts.model_policy_router import ModelPolicyRouter


ROOT = Path(__file__).resolve().parents[1]


class RuntimeCoreTests(unittest.TestCase):
    def test_estimate_tokens_is_positive_and_deterministic(self):
        self.assertEqual(estimate_tokens("abcd"), 1)
        self.assertEqual(estimate_tokens(""), 1)

    def test_frontmatter_reads_discovery_metadata(self):
        metadata = parse_frontmatter("---\nname: demo\ndescription: Example skill\n---\n\n# Body")
        self.assertEqual(metadata["name"], "demo")
        self.assertEqual(metadata["description"], "Example skill")

    def test_frontmatter_unfolds_block_description(self):
        metadata = parse_frontmatter("---\nname: demo\ndescription: >-\n  First line\n  second line\n---\n")
        self.assertEqual(metadata["description"], "First line second line")

    def test_plan_respects_profile_and_explicit_skill(self):
        result = RuntimeCore(ROOT).plan(
            "validar la calidad y evidencia de una respuesta",
            profile_name="balanced",
            requested_skills=["structured-output-repair"],
        )
        names = {item["name"] for item in result["skills"]}
        self.assertIn("structured-output-repair", names)
        self.assertLessEqual(
            result["context_stats"]["estimated_tokens"],
            result["budget"]["max_context_tokens"] + 80,
        )
        self.assertTrue(result["quality"]["require_evidence"])

    def test_private_profile_does_not_choose_remote_provider(self):
        result = RuntimeCore(ROOT).plan("trabajo privado", profile_name="private")
        self.assertEqual(result["provider"]["name"], "local")

    def test_private_profile_blocks_unverified_local_capability_instead_of_routing_remote(self):
        result = RuntimeCore(ROOT).plan("revisa una API y devuelve JSON", profile_name="private")
        self.assertNotIn(result["provider"]["name"], {"openai-compatible", "anthropic", "gemini", "deepseek", "qwen", "glm", "mistral"})
        self.assertIn(result["provider"]["name"], {"local", "unconfigured"})

    def test_registry_loads_all_provider_families(self):
        registry = RuntimeCore(ROOT).registry
        self.assertEqual(registry.validate()["status"], "PASSED")
        self.assertEqual(len(registry.providers()), 8)
        self.assertEqual(registry.resolve("deepseek", "deepseek-flash")["model_id"], "deepseek-flash")
        self.assertEqual(
            registry.capability_status(registry.resolve("deepseek", "deepseek-flash"), "vision"),
            "yes",
        )

    def test_unknown_capability_does_not_route_as_supported(self):
        registry = RuntimeCore(ROOT).registry
        selected = registry.select(
            RuntimeCore(ROOT).profile("balanced"),
            requirements=["audio_input_or_output"],
            requested="deepseek",
        )
        self.assertEqual(selected["status"], "blocked")

    def test_registry_rejects_literal_secret_values(self):
        registry = CapabilityRegistry({
            "unsafe": {
                "id": "unsafe",
                "adapter": "openai-compatible",
                "auth": {"mode": "api_key_ref", "api_key": "sk-live-secret"},
                "capabilities": {
                    "text_input": True,
                    "text_output": True,
                    "context_tokens": 1000,
                    "structured_output": True,
                    "tool_calling": True,
                    "languages": ["auto"],
                },
            }
        })
        self.assertEqual(registry.validate()["status"], "FAIL")

    def test_router_prefers_quality_within_cost_and_latency_gates(self):
        request = {
            "request_id": "r-1",
            "quality_floor": "high",
            "required_capabilities": ["text", "structured_output"],
            "privacy_class": "public",
            "budgets": {"max_latency_ms": 1000, "max_cost": {"amount": 0.10}},
        }
        candidates = [
            {"id": "cheap", "capabilities": {"text": True, "structured_output": True}, "quality_score": 0.82, "p95_ms": 200, "cost_per_task": 0.01, "reliability_score": 0.90},
            {"id": "slow", "capabilities": {"text": True, "structured_output": True}, "quality_score": 0.95, "p95_ms": 2000, "cost_per_task": 0.02},
        ]
        result = ModelPolicyRouter({"require_verified_capabilities": True}).route(request, candidates)
        self.assertEqual(result["selected"]["id"], "cheap")
        self.assertEqual(result["rejected_candidates"][0]["id"], "slow")

    def test_router_preserves_sensitive_data_boundary(self):
        request = {"request_id": "r-2", "privacy_class": "confidential", "required_capabilities": ["text"], "allow_remote": True}
        remote = {"id": "remote", "is_remote": True, "capabilities": {"text": True}, "data_classifications_allowed": ["public"]}
        local = {"id": "local", "is_remote": False, "capabilities": {"text": True}, "data_classifications_allowed": ["confidential"]}
        result = ModelPolicyRouter({"require_verified_capabilities": True, "sensitive_data_remote": "deny"}).route(request, [remote, local])
        self.assertEqual(result["selected"]["id"], "local")

    def test_cascade_retries_transient_failure_and_keeps_request_id(self):
        calls = []

        class Timeout(Exception):
            error_class = "timeout"

        def invoke(candidate, attempt):
            calls.append(attempt)
            if len(calls) == 1:
                raise Timeout()
            return {"answer": "ok"}

        cascade = ModelFallbackCascade({"retry": {"max_attempts_per_candidate": 2, "max_total_attempts": 2}}, sleep=lambda _: None)
        result = cascade.execute({"request_id": "r-3"}, [{"id": "primary"}], invoke)
        self.assertEqual(result["status"], "succeeded")
        self.assertEqual(len(calls), 2)
        self.assertTrue(all(item["request_id"] == "r-3" for item in calls))

    def test_cascade_blocks_non_idempotent_side_effect(self):
        result = ModelFallbackCascade().execute({"request_id": "r-4", "side_effect_class": "external"}, [{"id": "primary"}], lambda *_: None)
        self.assertEqual(result["status"], "blocked")

    def test_circuit_breaker_opens_after_transient_failures(self):
        breaker = CircuitBreaker(failure_threshold=2, cooldown_seconds=100)
        breaker.failure("primary", "timeout")
        breaker.failure("primary", "timeout")
        self.assertFalse(breaker.allow("primary"))


if __name__ == "__main__":
    unittest.main()
