# Provider Adapter Normalizer

`provider_adapter_normalizer.py` is the protocol boundary for Runtime Core.
It converts a provider-neutral request into a provider-shaped dictionary and
folds complete responses or stream chunks back into one stable contract. It
does not perform HTTP, hold credentials, execute tools, or choose a provider.

## Minimal usage

```python
from scripts.provider_adapter_normalizer import normalize_request, normalize_response

contract = {
    "request": {
        "request_id": "req-123",
        "model": {
            "provider_id": "openai-compatible",
            "model_id": "configured-model",
            "adapter": "openai-compatible",
            "dialect": "chat_completions",
        },
        "messages": [{"role": "user", "content": [{"type": "text", "text": "Hola"}]}],
        "tools": [],
        "output_contract": {"mode": "text"},
        "modality": "text",
        "generation": {"max_output_tokens": 512},
        "stream": {"enabled": False, "include_usage": True},
    },
    "policy": {
        "max_input_tokens": 2000,
        "max_output_tokens": 512,
        "allow_cache": False,
        "side_effect_class": "none",
    },
}

capabilities = {
    "text_input": True,
    "structured_output": {"status": "verified", "modes": ["json_schema"]},
    "tool_calling": {"status": "verified"},
    "streaming": {"status": "verified"},
}

normalized = normalize_request(contract, capabilities)
response = normalize_response("openai-compatible", raw_response, "req-123")
```

## Adapter selection

The adapter is selected from `request.model.adapter`, unless the caller passes
the explicit `adapter` argument. Supported values are:

`openai-compatible`, `anthropic`, `gemini`, `deepseek`, `qwen`, `dashscope`,
`zhipu`, `glm`, `mistral`, `ollama`, and `vllm`.

Los aliases declarativos `anthropic-compatible` y
`google-genai-compatible` se resuelven a sus adaptadores canónicos. El alias
`local-process` exige un modelo `ollama/...` o `vllm/...`; no se elige uno por
intuición.

OpenAI-compatible, DeepSeek, Qwen, GLM, Mistral, and vLLM default to Chat
Completions. Set `model.dialect` to `responses` for the supported Responses
dialects. Ollama uses its native message shape; it is not treated as equivalent
to vLLM merely because both can run locally.

## Safety boundaries

- Required capabilities with status `unknown` block normalization.
- JSON Schema output is never replaced with prompt instructions.
- Tool arguments are data until schema validation succeeds.
- Reasoning fields are not forwarded between providers by default.
- Idempotency keys are deterministic and exclude credential fields.
- External or destructive retries return `reconcile_first` unless idempotency
  is verified by the provider or a client-side tool ledger.
- `StreamNormalizer` emits stable events and only completes a tool call after
  all argument fragments have been accumulated.

The network layer should add authentication, timeouts, backoff, provider
headers, and tool execution outside this module.

## Verification

```bash
python -m py_compile scripts/provider_adapter_normalizer.py
python -m unittest tests.test_provider_adapter_normalizer -v
```

The focused suite covers all declared dialect identifiers, message ordering,
tool IDs, schema preservation, stream accumulation, usage normalization,
error classification, retry safety, and deterministic idempotency.
