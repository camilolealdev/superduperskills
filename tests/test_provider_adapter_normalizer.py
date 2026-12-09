import unittest

from scripts.provider_adapter_normalizer import (
    NormalizationError,
    StreamNormalizer,
    classify_error,
    make_idempotency_key,
    normalize_request,
    normalize_response,
    retry_decision,
)


def contract(adapter="openai-compatible", **overrides):
    request = {
        "request_id": "req-1",
        "model": {"provider_id": adapter, "model_id": "demo", "adapter": adapter},
        "messages": [{"role": "user", "content": [{"type": "text", "text": "hola"}]}],
        "tools": [],
        "output_contract": {"mode": "text"},
        "modality": "text",
        "generation": {"max_output_tokens": 32},
        "stream": {"enabled": False, "include_usage": True},
    }
    request.update(overrides)
    return {"request": request, "policy": {"allow_cache": False, "side_effect_class": "none"}}


class ProviderAdapterNormalizerTests(unittest.TestCase):
    CAPABILITIES = {"text_input": True, "tool_calling": True, "structured_output": {"status": "verified", "modes": ["json_object", "json_schema"]}, "streaming": True, "vision": True}

    def test_openai_mapping_preserves_message_order_and_schema(self):
        result = normalize_request(contract(output_contract={"mode": "json_schema", "schema": {"type": "object", "properties": {"ok": {"type": "boolean"}}, "required": ["ok"]}}), self.CAPABILITIES)
        self.assertEqual([m["role"] for m in result.payload["messages"]], ["user"])
        self.assertEqual(result.payload["response_format"]["type"], "json_schema")
        self.assertTrue(result.executable)

    def test_anthropic_separates_system_and_user_messages(self):
        c = contract("anthropic")
        c["request"]["messages"] = [{"role": "system", "content": "rules"}, {"role": "user", "content": "question"}]
        result = normalize_request(c, self.CAPABILITIES)
        self.assertEqual(result.payload["system"][0]["text"], "rules")
        self.assertEqual(result.payload["messages"][0]["role"], "user")

    def test_unknown_required_capability_blocks(self):
        c = contract(stream={"enabled": True, "include_usage": False})
        with self.assertRaises(NormalizationError) as ctx:
            normalize_request(c, {"text_input": True, "streaming": "unknown"}, adapter="openai-compatible")
        self.assertEqual(ctx.exception.code, "capability_mismatch")

    def test_tools_keep_ids_and_are_not_rendered_as_text(self):
        c = contract()
        c["request"]["tools"] = [{"id": "weather", "name": "weather", "description": "weather", "input_schema": {"type": "object"}}]
        c["request"]["messages"].append({"role": "assistant", "content": [{"type": "tool_call", "id": "call-1", "name": "weather", "arguments": {"city": "Bogota"}}]})
        result = normalize_request(c, self.CAPABILITIES)
        self.assertEqual(result.payload["tools"][0]["function"]["name"], "weather")
        self.assertEqual(result.payload["messages"][1]["tool_calls"][0]["id"], "call-1")

    def test_idempotency_key_is_stable_and_secret_free(self):
        first = make_idempotency_key({"prompt": "x", "api_key": "secret"})
        second = make_idempotency_key({"api_key": "other", "prompt": "x"})
        self.assertEqual(first, second)
        self.assertNotIn("secret", first)

    def test_openai_stream_accumulates_text_and_tool_arguments(self):
        stream = StreamNormalizer("openai-compatible", "req-1")
        stream.feed({"choices": [{"delta": {"content": "he"}, "finish_reason": None}]})
        stream.feed({"choices": [{"delta": {"content": "llo", "tool_calls": [{"index": 0, "id": "call-1", "function": {"name": "weather", "arguments": '{"city":"Bog'}}]}, "finish_reason": None}]})
        stream.feed({"choices": [{"delta": {"tool_calls": [{"index": 0, "function": {"arguments": 'ota"}'}}]}, "finish_reason": "tool_calls"}]})
        result = stream.finish()
        self.assertEqual(result["output"][0], {"type": "text", "text": "hello"})
        self.assertEqual(result["output"][1]["arguments"], {"city": "Bogota"})

    def test_ollama_done_chunk_normalizes_usage(self):
        stream = StreamNormalizer("ollama", "req-1")
        stream.feed({"message": {"role": "assistant", "content": "ok"}, "done": False})
        stream.feed({"message": {"role": "assistant", "content": ""}, "done": True, "done_reason": "stop", "prompt_eval_count": 3, "eval_count": 2})
        result = stream.finish()
        self.assertEqual(result["usage"]["input_tokens"], 3)
        self.assertEqual(result["status"], "completed")

    def test_error_taxonomy_does_not_retry_invalid_request(self):
        error = classify_error(400, {"error": {"type": "invalid_request_error", "message": "bad schema"}})
        self.assertEqual(error["type"], "schema_invalid")
        self.assertFalse(error["retryable"])

    def test_external_side_effect_requires_reconciliation_without_idempotency(self):
        error = classify_error(503, {"error": {"message": "temporarily unavailable"}})
        decision = retry_decision(error, "external", "unknown")
        self.assertEqual(decision["action"], "reconcile_first")
        self.assertTrue(decision["reuse_key"])

    def test_openai_responses_dialect_uses_input_and_text_format(self):
        c = contract()
        c["request"]["model"]["dialect"] = "responses"
        c["request"]["output_contract"] = {"mode": "json_schema", "schema": {"type": "object"}}
        result = normalize_request(c, self.CAPABILITIES)
        self.assertIn("input", result.payload)
        self.assertEqual(result.payload["text"]["format"]["type"], "json_schema")

    def test_all_declared_provider_dialects_produce_payloads(self):
        adapters = ["openai-compatible", "anthropic", "gemini", "deepseek", "qwen", "glm", "mistral", "ollama", "vllm"]
        for adapter in adapters:
            with self.subTest(adapter=adapter):
                result = normalize_request(contract(adapter), self.CAPABILITIES, adapter=adapter)
                self.assertTrue(result.executable)
                self.assertIsInstance(result.payload, dict)

    def test_registry_adapter_aliases_and_local_process_are_resolved(self):
        anthropic = normalize_request(contract("anthropic-compatible"), self.CAPABILITIES)
        gemini = normalize_request(contract("google-genai-compatible"), self.CAPABILITIES)
        local = contract("local-process")
        local["request"]["model"]["model_id"] = "ollama/demo"
        ollama = normalize_request(local, self.CAPABILITIES)
        self.assertEqual(anthropic.adapter, "anthropic")
        self.assertEqual(gemini.adapter, "gemini")
        self.assertEqual(ollama.adapter, "ollama")

    def test_response_normalizer_handles_anthropic_tool_use(self):
        result = normalize_response("anthropic", {"type": "message", "id": "msg-1", "content": [{"type": "tool_use", "id": "tool-1", "name": "weather", "input": {"city": "Bogota"}}], "stop_reason": "tool_use", "usage": {"input_tokens": 4, "output_tokens": 6}}, "req-1")
        self.assertEqual(result["status"], "tool_call")
        self.assertEqual(result["output"][0]["id"], "tool-1")


if __name__ == "__main__":
    unittest.main()
