#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Provider-neutral request/response normalization for Runtime Core v1.

The module is deliberately stdlib-only.  It translates a small neutral
contract into provider-shaped dictionaries, but never performs HTTP calls or
executes tools.  Network clients can consume ``NormalizedRequest.payload`` and
feed provider responses into ``normalize_response`` or ``StreamNormalizer``.
"""

from __future__ import annotations

import hashlib
import json
from copy import deepcopy
from dataclasses import dataclass, field
from typing import Any, Dict, Iterable, List, Mapping, Optional, Sequence, Tuple


SUPPORTED_ADAPTERS = {
    "openai-compatible",
    "anthropic",
    "gemini",
    "deepseek",
    "qwen",
    "dashscope",
    "zhipu",
    "glm",
    "mistral",
    "ollama",
    "vllm",
}

ADAPTER_ALIASES = {
    "anthropic-compatible": "anthropic",
    "google-genai-compatible": "gemini",
}

RETRYABLE_ERRORS = {
    "transport_error",
    "rate_limit",
    "overloaded",
    "timeout",
    "provider_unavailable",
}

NON_RETRYABLE_ERRORS = {
    "authentication_error",
    "authorization_error",
    "invalid_request",
    "capability_mismatch",
    "context_limit",
    "output_limit",
    "content_filter",
    "safety_refusal",
    "schema_invalid",
    "tool_arguments_invalid",
    "idempotency_conflict",
}


class NormalizationError(ValueError):
    """A request cannot be safely translated to the selected dialect."""

    def __init__(self, code: str, message: str, *, fields: Sequence[str] = ()) -> None:
        self.code = code
        self.fields = list(fields)
        super().__init__(message)


@dataclass
class NormalizedRequest:
    adapter: str
    request: Dict[str, Any]
    payload: Dict[str, Any]
    mapped_fields: List[str] = field(default_factory=list)
    unmapped_fields: List[str] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)
    capability_checks: List[Dict[str, Any]] = field(default_factory=list)
    executable: bool = True

    def as_dict(self) -> Dict[str, Any]:
        return {
            "adapter": self.adapter,
            "request": self.request,
            "payload": self.payload,
            "mapped_fields": self.mapped_fields,
            "unmapped_fields": self.unmapped_fields,
            "warnings": self.warnings,
            "capability_checks": self.capability_checks,
            "executable": self.executable,
        }


def _canonical(value: Any) -> Any:
    """Return a JSON-safe copy with secrets and volatile fields removed."""
    volatile = {"request_id", "provider_response_id", "created", "timestamp"}
    secret_names = {"api_key", "authorization", "token", "password", "secret"}
    if isinstance(value, Mapping):
        return {
            str(key): _canonical(item)
            for key, item in sorted(value.items(), key=lambda pair: str(pair[0]))
            if str(key).lower() not in volatile and str(key).lower() not in secret_names
        }
    if isinstance(value, (list, tuple)):
        return [_canonical(item) for item in value]
    return value


def canonical_json(value: Any) -> str:
    return json.dumps(_canonical(value), ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def make_idempotency_key(request: Mapping[str, Any], scope: str = "logical_request") -> str:
    """Create a deterministic key without putting credentials in the key."""
    if scope not in {"logical_request", "tool_execution"}:
        raise ValueError("scope must be logical_request or tool_execution")
    digest = hashlib.sha256((scope + ":" + canonical_json(request)).encode("utf-8")).hexdigest()
    return "sds-" + digest


def retry_decision(
    error: Mapping[str, Any],
    side_effect_class: str = "none",
    idempotency_support: str = "unknown",
) -> Dict[str, Any]:
    """Decide whether a retry is safe without duplicating an external effect."""
    error_type = str(error.get("type", ""))
    if error_type not in RETRYABLE_ERRORS or not error.get("retryable", False):
        return {"action": "do_not_retry", "reason": "error_not_retryable", "reuse_key": False}
    if side_effect_class in {"external", "destructive"} and idempotency_support not in {"provider", "client_only"}:
        return {"action": "reconcile_first", "reason": "idempotency_not_verified", "reuse_key": True}
    return {"action": "retry", "reason": "transient_failure", "reuse_key": True}


def _status(capabilities: Mapping[str, Any], name: str) -> Any:
    value = capabilities.get(name, "unknown")
    if isinstance(value, Mapping):
        return value.get("status", "unknown")
    return value


def _is_supported(value: Any) -> bool:
    return value is True or value in {"true", "supported", "declared", "verified", "observed"}


def _canonical_adapter(model: Mapping[str, Any], requested: Optional[str]) -> str:
    candidate = requested or model.get("adapter") or model.get("provider_id")
    candidate = ADAPTER_ALIASES.get(str(candidate), str(candidate))
    if candidate == "local-process":
        provider_id = str(model.get("provider_id", "")).lower()
        model_id = str(model.get("model_id", "")).lower()
        if provider_id == "ollama" or model_id.startswith("ollama/"):
            return "ollama"
        if provider_id == "vllm" or model_id.startswith("vllm/"):
            return "vllm"
        raise NormalizationError("invalid_request", "local-process requires an ollama or vllm model", fields=["request.model.model_id"])
    return candidate


def _capability_check(
    checks: List[Dict[str, Any]], capabilities: Mapping[str, Any], name: str, required: bool
) -> None:
    value = _status(capabilities, name)
    ok = _is_supported(value)
    checks.append({"capability": name, "status": value, "required": required, "ok": ok or not required})
    if required and not ok:
        raise NormalizationError(
            "capability_mismatch",
            "Required capability is not verified: " + name,
            fields=[name],
        )


def _text_only(parts: Sequence[Mapping[str, Any]]) -> Optional[str]:
    if parts and all(part.get("type") == "text" for part in parts):
        return "".join(str(part.get("text", "")) for part in parts)
    return None


def _openai_content(parts: Any) -> Any:
    if isinstance(parts, str):
        return parts
    if not isinstance(parts, Sequence) or isinstance(parts, (bytes, bytearray)):
        return parts
    text = _text_only(parts)
    if text is not None:
        return text
    result: List[Dict[str, Any]] = []
    for part in parts:
        kind = part.get("type")
        if kind == "text":
            result.append({"type": "text", "text": str(part.get("text", ""))})
        elif kind in {"image", "image_url"}:
            source = part.get("source", part.get("image_url", part.get("url")))
            result.append({"type": "image_url", "image_url": source if isinstance(source, Mapping) else {"url": source}})
        elif kind == "audio":
            result.append({"type": "input_audio", "input_audio": part.get("input_audio", part.get("data"))})
        elif kind in {"file", "video"}:
            result.append({"type": kind, "file": part.get("file", part.get("data"))})
        else:
            result.append(dict(part))
    return result


def _anthropic_content(parts: Any) -> Any:
    if isinstance(parts, str):
        return parts
    result: List[Dict[str, Any]] = []
    for part in parts or []:
        kind = part.get("type")
        if kind == "text":
            result.append({"type": "text", "text": str(part.get("text", ""))})
        elif kind == "image":
            source = part.get("source", part.get("image"))
            if isinstance(source, Mapping):
                result.append({"type": "image", "source": dict(source)})
            else:
                result.append({"type": "image", "source": {"type": "url", "url": source}})
        elif kind == "tool_call":
            result.append({
                "type": "tool_use",
                "id": part.get("id"),
                "name": part.get("name"),
                "input": deepcopy(part.get("arguments", part.get("input", {}))),
            })
        elif kind == "tool_result":
            result.append({
                "type": "tool_result",
                "tool_use_id": part.get("tool_call_id", part.get("id")),
                "content": part.get("content", part.get("result", "")),
                **({"is_error": True} if part.get("is_error") else {}),
            })
        else:
            result.append(dict(part))
    return result


def _gemini_parts(parts: Any) -> List[Dict[str, Any]]:
    if isinstance(parts, str):
        return [{"text": parts}]
    result: List[Dict[str, Any]] = []
    for part in parts or []:
        kind = part.get("type")
        if kind == "text":
            result.append({"text": str(part.get("text", ""))})
        elif kind == "image":
            if part.get("uri") or part.get("file_uri"):
                result.append({"fileData": {"fileUri": part.get("uri", part.get("file_uri")), "mimeType": part.get("mime_type")}})
            else:
                result.append({"inlineData": {"data": part.get("data"), "mimeType": part.get("mime_type")}})
        elif kind == "tool_call":
            result.append({"functionCall": {"name": part.get("name"), "args": deepcopy(part.get("arguments", {}))}})
        elif kind == "tool_result":
            result.append({"functionResponse": {"name": part.get("name"), "response": deepcopy(part.get("result", part.get("content", {})))}})
        else:
            result.append(dict(part))
    return result


def _neutral_messages(contract: Mapping[str, Any]) -> List[Mapping[str, Any]]:
    messages = contract.get("request", {}).get("messages", [])
    if not isinstance(messages, Sequence):
        raise NormalizationError("invalid_request", "request.messages must be an ordered list", fields=["request.messages"])
    return list(messages)


def _tools(contract: Mapping[str, Any]) -> List[Mapping[str, Any]]:
    tools = contract.get("request", {}).get("tools", [])
    if not isinstance(tools, Sequence):
        raise NormalizationError("invalid_request", "request.tools must be a list", fields=["request.tools"])
    return list(tools)


def _tool_openai(tool: Mapping[str, Any]) -> Dict[str, Any]:
    return {
        "type": "function",
        "function": {
            "name": tool.get("name"),
            "description": tool.get("description", ""),
            "parameters": deepcopy(tool.get("input_schema", {"type": "object", "properties": {}})),
        },
    }


def _tool_anthropic(tool: Mapping[str, Any]) -> Dict[str, Any]:
    return {
        "name": tool.get("name"),
        "description": tool.get("description", ""),
        "input_schema": deepcopy(tool.get("input_schema", {"type": "object", "properties": {}})),
    }


def _tool_gemini(tool: Mapping[str, Any]) -> Dict[str, Any]:
    return {
        "name": tool.get("name"),
        "description": tool.get("description", ""),
        "parameters": deepcopy(tool.get("input_schema", {"type": "object", "properties": {}})),
    }


def _message_openai(message: Mapping[str, Any]) -> Dict[str, Any]:
    role = message.get("role")
    content = _openai_content(message.get("content", ""))
    item: Dict[str, Any] = {"role": role, "content": content}
    for part in message.get("content", []) if isinstance(message.get("content"), list) else []:
        if part.get("type") == "tool_call":
            item.setdefault("tool_calls", []).append({
                "id": part.get("id"),
                "type": "function",
                "function": {"name": part.get("name"), "arguments": json.dumps(part.get("arguments", {}), separators=(",", ":"))},
            })
        elif part.get("type") == "tool_result":
            item["role"] = "tool"
            item["tool_call_id"] = part.get("tool_call_id", part.get("id"))
            item["content"] = part.get("content", part.get("result", ""))
    if message.get("tool_calls"):
        item["tool_calls"] = deepcopy(message["tool_calls"])
    if message.get("tool_call_id"):
        item["tool_call_id"] = message["tool_call_id"]
    return item


def _message_anthropic(message: Mapping[str, Any]) -> Dict[str, Any]:
    return {"role": message.get("role"), "content": _anthropic_content(message.get("content", ""))}


def _message_gemini(message: Mapping[str, Any]) -> Dict[str, Any]:
    role = message.get("role")
    if role == "assistant":
        role = "model"
    if role in {"system", "developer"}:
        role = "user"
    return {"role": role, "parts": _gemini_parts(message.get("content", ""))}


def _schema_payload(contract: Mapping[str, Any], provider: str) -> Optional[Dict[str, Any]]:
    output = contract.get("request", {}).get("output_contract", {})
    if not isinstance(output, Mapping) or output.get("mode", "text") == "text":
        return None
    schema = deepcopy(output.get("schema"))
    mode = output.get("mode")
    if mode == "json_object":
        return {"type": "json_object"}
    if mode != "json_schema" or not isinstance(schema, Mapping):
        raise NormalizationError("invalid_request", "json_schema output requires output_contract.schema", fields=["request.output_contract"])
    if provider == "gemini":
        return {"responseMimeType": "application/json", "responseSchema": schema}
    if provider == "ollama":
        return schema
    if provider == "anthropic":
        return {"type": "json_schema", "schema": schema}
    return {"type": "json_schema", "name": output.get("name", "response"), "schema": schema, "strict": bool(output.get("strict", True))}


def _build_openai_chat(contract: Mapping[str, Any], provider: str) -> Dict[str, Any]:
    request = contract["request"]
    payload: Dict[str, Any] = {
        "model": request.get("model", {}).get("model_id"),
        "messages": [_message_openai(message) for message in _neutral_messages(contract)],
    }
    if _tools(contract):
        payload["tools"] = [_tool_openai(tool) for tool in _tools(contract)]
    output = request.get("output_contract", {})
    schema = _schema_payload(contract, provider)
    if schema is not None:
        payload["response_format"] = schema
    generation = request.get("generation", {})
    for key in ("temperature", "top_p", "stop", "seed"):
        if key in generation:
            payload[key] = generation[key]
    if generation.get("max_output_tokens") is not None:
        payload["max_tokens"] = generation["max_output_tokens"]
    if request.get("stream", {}).get("enabled"):
        payload["stream"] = True
        if request.get("stream", {}).get("include_usage"):
            payload["stream_options"] = {"include_usage": True}
    if request.get("reasoning_effort") is not None:
        payload["reasoning_effort"] = request["reasoning_effort"]
    return payload


def _build_anthropic(contract: Mapping[str, Any]) -> Dict[str, Any]:
    request = contract["request"]
    messages = _neutral_messages(contract)
    system_blocks: List[Any] = []
    user_messages: List[Dict[str, Any]] = []
    for message in messages:
        role = message.get("role")
        if role in {"system", "developer"}:
            system_blocks.extend(_anthropic_content(message.get("content", "")) if isinstance(message.get("content"), list) else [{"type": "text", "text": str(message.get("content", ""))}])
        else:
            user_messages.append(_message_anthropic(message))
    payload: Dict[str, Any] = {
        "model": request.get("model", {}).get("model_id"),
        "messages": user_messages,
        "max_tokens": request.get("generation", {}).get("max_output_tokens", 1024),
    }
    if system_blocks:
        payload["system"] = system_blocks
    if _tools(contract):
        payload["tools"] = [_tool_anthropic(tool) for tool in _tools(contract)]
    schema = _schema_payload(contract, "anthropic")
    if schema is not None:
        payload["output_config"] = {"format": schema}
    if request.get("stream", {}).get("enabled"):
        payload["stream"] = True
    if request.get("generation", {}).get("temperature") is not None:
        payload["temperature"] = request["generation"]["temperature"]
    return payload


def _build_gemini(contract: Mapping[str, Any]) -> Dict[str, Any]:
    request = contract["request"]
    contents: List[Dict[str, Any]] = []
    system_parts: List[Dict[str, Any]] = []
    for message in _neutral_messages(contract):
        if message.get("role") in {"system", "developer"}:
            system_parts.extend(_gemini_parts(message.get("content", "")))
        else:
            contents.append(_message_gemini(message))
    generation: Dict[str, Any] = {}
    schema = _schema_payload(contract, "gemini")
    if schema:
        generation.update(schema)
    for key in ("temperature", "top_p", "stop_sequences", "max_output_tokens"):
        if key in request.get("generation", {}):
            generation[key] = request["generation"][key]
    payload: Dict[str, Any] = {"contents": contents}
    if system_parts:
        payload["systemInstruction"] = {"parts": system_parts}
    if generation:
        payload["generationConfig"] = generation
    if _tools(contract):
        payload["tools"] = [{"functionDeclarations": [_tool_gemini(tool) for tool in _tools(contract)]}]
    if request.get("stream", {}).get("enabled"):
        payload["_transport"] = "streamGenerateContent"
    return payload


def _build_ollama(contract: Mapping[str, Any]) -> Dict[str, Any]:
    request = contract["request"]
    payload: Dict[str, Any] = {
        "model": request.get("model", {}).get("model_id"),
        "messages": [_message_openai(message) for message in _neutral_messages(contract)],
        "stream": bool(request.get("stream", {}).get("enabled")),
    }
    if _tools(contract):
        payload["tools"] = [_tool_openai(tool) for tool in _tools(contract)]
    schema = _schema_payload(contract, "ollama")
    if schema is not None:
        payload["format"] = schema
    options = {}
    generation = request.get("generation", {})
    if generation.get("temperature") is not None:
        options["temperature"] = generation["temperature"]
    if generation.get("max_output_tokens") is not None:
        options["num_predict"] = generation["max_output_tokens"]
    if options:
        payload["options"] = options
    return payload


def _build_responses(contract: Mapping[str, Any], provider: str) -> Dict[str, Any]:
    request = contract["request"]
    input_items: List[Dict[str, Any]] = []
    for message in _neutral_messages(contract):
        input_items.append({"role": message.get("role"), "content": _openai_content(message.get("content", ""))})
    payload: Dict[str, Any] = {
        "model": request.get("model", {}).get("model_id"),
        "input": input_items,
    }
    if _tools(contract):
        payload["tools"] = [_tool_openai(tool) for tool in _tools(contract)]
    schema = _schema_payload(contract, provider)
    if schema is not None:
        payload["text"] = {"format": schema}
    if request.get("stream", {}).get("enabled"):
        payload["stream"] = True
    if request.get("generation", {}).get("max_output_tokens") is not None:
        payload["max_output_tokens"] = request["generation"]["max_output_tokens"]
    return payload


def _validate_contract(contract: Mapping[str, Any]) -> None:
    request = contract.get("request")
    policy = contract.get("policy")
    if not isinstance(request, Mapping) or not isinstance(policy, Mapping):
        raise NormalizationError("invalid_request", "contract requires request and policy sections")
    if not isinstance(request.get("messages", []), Sequence):
        raise NormalizationError("invalid_request", "request.messages must be a list")
    if request.get("output_contract", {}).get("mode") == "json_schema" and not request.get("output_contract", {}).get("schema"):
        raise NormalizationError("invalid_request", "json_schema requires a schema")
    if request.get("side_effect_class") and request["side_effect_class"] not in {"none", "reversible", "external", "destructive"}:
        raise NormalizationError("invalid_request", "invalid side_effect_class")


def normalize_request(
    contract: Mapping[str, Any],
    capabilities: Mapping[str, Any],
    adapter: Optional[str] = None,
) -> NormalizedRequest:
    """Validate capabilities and translate a neutral contract."""
    _validate_contract(contract)
    request = deepcopy(dict(contract["request"]))
    model = request.setdefault("model", {})
    selected = _canonical_adapter(model, adapter)
    if selected not in SUPPORTED_ADAPTERS:
        raise NormalizationError("invalid_request", "unsupported adapter: " + str(selected), fields=["request.model.adapter"])
    model["adapter"] = selected
    checks: List[Dict[str, Any]] = []
    _capability_check(checks, capabilities, "text_input", True)
    if request.get("tools"):
        _capability_check(checks, capabilities, "tool_calling", True)
    output_mode = request.get("output_contract", {}).get("mode", "text")
    if output_mode != "text":
        _capability_check(checks, capabilities, "structured_output", True)
        modes = capabilities.get("structured_output", {}).get("modes", []) if isinstance(capabilities.get("structured_output"), Mapping) else []
        if output_mode == "json_schema" and modes and "json_schema" not in modes:
            raise NormalizationError("capability_mismatch", "provider does not verify json_schema output", fields=["structured_output.modes"])
    if request.get("stream", {}).get("enabled"):
        _capability_check(checks, capabilities, "streaming", True)
    modality = request.get("modality", "text")
    if modality in {"vision", "mixed"}:
        _capability_check(checks, capabilities, "vision", True)
    mapped: List[str] = ["request.messages", "request.model"]
    unmapped: List[str] = []
    warnings: List[str] = []
    if selected in {"anthropic"}:
        payload = _build_anthropic({"request": request, "policy": contract["policy"]})
        mapped.extend(["request.messages", "request.tools", "request.output_contract"])
    elif selected == "gemini":
        payload = _build_gemini({"request": request, "policy": contract["policy"]})
        mapped.extend(["request.messages", "request.tools", "request.output_contract"])
    elif selected == "ollama":
        payload = _build_ollama({"request": request, "policy": contract["policy"]})
        mapped.extend(["request.messages", "request.tools", "request.output_contract"])
    elif selected in {"openai-compatible", "deepseek", "mistral"} and request.get("model", {}).get("dialect") == "responses":
        payload = _build_responses({"request": request, "policy": contract["policy"]}, selected)
        mapped.extend(["request.messages", "request.tools", "request.output_contract"])
    elif selected == "deepseek" and request.get("model", {}).get("dialect") == "responses":
        payload = _build_responses({"request": request, "policy": contract["policy"]}, selected)
        mapped.extend(["request.messages", "request.tools", "request.output_contract"])
    else:
        payload = _build_openai_chat({"request": request, "policy": contract["policy"]}, selected)
        mapped.extend(["request.messages", "request.tools", "request.output_contract"])
    stream = request.get("stream", {})
    if stream.get("emit_reasoning"):
        warnings.append("reasoning output is never forwarded unless explicitly supported by the adapter")
    if request.get("policy", {}).get("allow_cache") is False or contract["policy"].get("allow_cache") is False:
        unmapped.append("policy.allow_cache:provider_cache_disabled")
    request["idempotency"] = dict(request.get("idempotency") or {})
    request["idempotency"].setdefault("scope", "logical_request")
    request["idempotency"].setdefault("key", make_idempotency_key(request, request["idempotency"]["scope"]))
    side_effect = contract["policy"].get("side_effect_class", "none")
    idempotency_support = _status(capabilities, "idempotency")
    if side_effect in {"external", "destructive"} and idempotency_support == "unknown":
        warnings.append("external side effect requires provider or client idempotency verification before retry")
    return NormalizedRequest(selected, request, payload, sorted(set(mapped)), sorted(set(unmapped)), warnings, checks, True)


def classify_error(status: Optional[int], body: Any = None, *, stream: bool = False) -> Dict[str, Any]:
    """Map heterogeneous provider failures to a stable error contract."""
    raw = body if isinstance(body, Mapping) else {}
    error = raw.get("error", raw)
    if not isinstance(error, Mapping):
        error = {}
    code = str(error.get("code", error.get("type", raw.get("code", "")))).lower()
    message = str(error.get("message", raw.get("message", "provider request failed")))
    lower = (code + " " + message).lower()
    if "idempot" in lower or "duplicate" in lower:
        kind = "idempotency_conflict"
    elif status in {401, 403} or any(token in lower for token in ("auth", "api key", "permission")):
        kind = "authentication_error" if status == 401 else "authorization_error"
    elif status == 408 or "timeout" in lower:
        kind = "timeout"
    elif status == 429 or "rate limit" in lower or "quota" in lower:
        kind = "rate_limit"
    elif status in {502, 503, 504} or any(token in lower for token in ("overloaded", "unavailable")):
        kind = "overloaded" if "overload" in lower else "provider_unavailable"
    elif "context" in lower or "too many tokens" in lower:
        kind = "context_limit"
    elif "content filter" in lower or "safety" in lower or "moderation" in lower:
        kind = "content_filter"
    elif "schema" in lower or "json" in lower:
        kind = "schema_invalid"
    elif status is not None and 400 <= status < 500:
        kind = "invalid_request"
    elif status is not None and status >= 500:
        kind = "provider_internal"
    else:
        kind = "stream_truncated" if stream else "transport_error"
    retryable = kind in RETRYABLE_ERRORS
    return {
        "type": kind,
        "provider_code": code or None,
        "http_status": status,
        "message": message,
        "retryable": retryable,
        "safe_to_retry": retryable and kind != "timeout",
        "stream": stream,
    }


def _usage(raw: Mapping[str, Any]) -> Dict[str, Optional[int]]:
    usage = raw.get("usage", {})
    if not isinstance(usage, Mapping):
        usage = {}
    return {
        "input_tokens": usage.get("prompt_tokens", usage.get("input_tokens")),
        "output_tokens": usage.get("completion_tokens", usage.get("output_tokens")),
        "cached_input_tokens": usage.get("prompt_tokens_details", {}).get("cached_tokens") if isinstance(usage.get("prompt_tokens_details"), Mapping) else usage.get("cached_input_tokens"),
    }


def normalize_response(provider: str, raw: Any, request_id: str = "") -> Dict[str, Any]:
    """Normalize one complete provider response without executing tools."""
    if not isinstance(raw, Mapping):
        return {"request_id": request_id, "status": "failed", "error": classify_error(None, stream=False), "output": []}
    if raw.get("error") or raw.get("code") and not raw.get("output") and not raw.get("choices"):
        return {"request_id": request_id, "status": "failed", "error": classify_error(None, raw), "output": []}
    output: List[Dict[str, Any]] = []
    finish = raw.get("finish_reason", raw.get("done_reason"))
    provider_response_id = raw.get("id", raw.get("request_id"))
    usage = _usage(raw)
    if provider == "anthropic" or raw.get("type") == "message":
        for block in raw.get("content", []) or []:
            kind = block.get("type")
            if kind == "text":
                output.append({"type": "text", "text": block.get("text", "")})
            elif kind == "tool_use":
                output.append({"type": "tool_call", "id": block.get("id"), "name": block.get("name"), "arguments": block.get("input", {})})
            elif kind == "thinking":
                output.append({"type": "reasoning_summary", "text": block.get("thinking", "")})
        finish = raw.get("stop_reason", finish)
        usage = {"input_tokens": raw.get("usage", {}).get("input_tokens"), "output_tokens": raw.get("usage", {}).get("output_tokens"), "cached_input_tokens": None}
    elif provider == "gemini" or raw.get("candidates"):
        candidate = (raw.get("candidates") or [{}])[0]
        for part in (candidate.get("content", {}) or {}).get("parts", []) or []:
            if "text" in part:
                output.append({"type": "text", "text": part["text"]})
            if "functionCall" in part:
                call = part["functionCall"]
                output.append({"type": "tool_call", "name": call.get("name"), "arguments": call.get("args", {})})
        finish = candidate.get("finishReason", finish)
        usage_meta = raw.get("usageMetadata", {})
        usage = {"input_tokens": usage_meta.get("promptTokenCount"), "output_tokens": usage_meta.get("candidatesTokenCount"), "cached_input_tokens": usage_meta.get("cachedContentTokenCount")}
    elif raw.get("output") and isinstance(raw.get("output"), list):
        for item in raw["output"]:
            if item.get("type") in {"message", "text"}:
                text = item.get("text", item.get("content", ""))
                output.append({"type": "text", "text": text})
            elif item.get("type") in {"function_call", "tool_call"}:
                output.append({"type": "tool_call", "id": item.get("call_id", item.get("id")), "name": item.get("name", item.get("function", {}).get("name")), "arguments": item.get("arguments", {})})
        finish = raw.get("status", finish)
    elif raw.get("choices"):
        choice = raw["choices"][0] or {}
        message = choice.get("message", choice.get("delta", {})) or {}
        if message.get("content"):
            output.append({"type": "text", "text": message["content"]})
        for call in message.get("tool_calls", []) or []:
            function = call.get("function", {})
            arguments = function.get("arguments", {})
            if isinstance(arguments, str):
                try:
                    arguments = json.loads(arguments)
                except ValueError:
                    pass
            output.append({"type": "tool_call", "id": call.get("id"), "name": function.get("name"), "arguments": arguments})
        finish = choice.get("finish_reason", finish)
    elif raw.get("message"):
        message = raw["message"]
        if message.get("content"):
            output.append({"type": "text", "text": message["content"]})
        for call in message.get("tool_calls", []) or []:
            function = call.get("function", {})
            output.append({"type": "tool_call", "id": call.get("id"), "name": function.get("name"), "arguments": function.get("arguments", {})})
        finish = raw.get("done_reason", finish)
        usage = {"input_tokens": raw.get("prompt_eval_count"), "output_tokens": raw.get("eval_count"), "cached_input_tokens": raw.get("prompt_eval_cached_count")}
    status = "tool_call" if any(item["type"] == "tool_call" for item in output) else "completed"
    if finish in {"length", "content_filter", "incomplete"}:
        status = "incomplete"
    return {"request_id": request_id, "provider_response_id": provider_response_id, "status": status, "output": output, "finish_reason": finish, "usage": usage, "error": None}


class StreamNormalizer:
    """Fold provider chunks into stable events and a final normalized response."""

    def __init__(self, provider: str, request_id: str = "") -> None:
        self.provider = provider
        self.request_id = request_id
        self.sequence = 0
        self.events: List[Dict[str, Any]] = []
        self.text: List[str] = []
        self.tool_calls: Dict[str, Dict[str, Any]] = {}
        self.tool_indices: Dict[int, str] = {}
        self.error: Optional[Dict[str, Any]] = None
        self.finish_reason: Optional[str] = None
        self.usage: Dict[str, Optional[int]] = {"input_tokens": None, "output_tokens": None, "cached_input_tokens": None}

    def _emit(self, event_type: str, **data: Any) -> Dict[str, Any]:
        self.sequence += 1
        event = {"type": event_type, "request_id": self.request_id, "sequence": self.sequence, **data}
        self.events.append(event)
        return event

    def feed(self, chunk: Mapping[str, Any], status: Optional[int] = 200) -> List[Dict[str, Any]]:
        produced: List[Dict[str, Any]] = []
        if chunk.get("error") or chunk.get("type") == "error":
            self.error = classify_error(status, chunk, stream=True)
            produced.append(self._emit("stream.failed", error=self.error))
            return produced
        if self.provider == "anthropic" or chunk.get("type") in {"message_start", "content_block_delta", "message_delta", "message_stop"}:
            kind = chunk.get("type")
            if kind == "message_start":
                produced.append(self._emit("message.started", provider_event_id=chunk.get("message", {}).get("id")))
            elif kind == "content_block_delta":
                delta = chunk.get("delta", {})
                if delta.get("type") in {"text_delta", "thinking_delta"}:
                    event_type = "text.delta" if delta["type"] == "text_delta" else "reasoning.delta"
                    if event_type == "text.delta":
                        self.text.append(delta.get("text", ""))
                    produced.append(self._emit(event_type, text=delta.get("text", delta.get("thinking", ""))))
                elif delta.get("type") == "input_json_delta":
                    produced.append(self._emit("tool_call.arguments.delta", text=delta.get("partial_json", "")))
            elif kind == "message_delta":
                self.finish_reason = chunk.get("delta", {}).get("stop_reason")
                if chunk.get("usage"):
                    self.usage.update({"output_tokens": chunk["usage"].get("output_tokens")})
            elif kind == "message_stop":
                produced.append(self._emit("message.completed", finish_reason=self.finish_reason))
            return produced
        if chunk.get("choices"):
            choice = chunk["choices"][0] or {}
            delta = choice.get("delta", {}) or {}
            if delta.get("content"):
                self.text.append(delta["content"])
                produced.append(self._emit("text.delta", text=delta["content"]))
            for call in delta.get("tool_calls", []) or []:
                index = int(call.get("index", 0))
                call_id = call.get("id") or self.tool_indices.get(index) or "index-" + str(index)
                self.tool_indices[index] = call_id
                entry = self.tool_calls.setdefault(call_id, {"id": call.get("id"), "name": "", "arguments": ""})
                function = call.get("function", {})
                if function.get("name"):
                    entry["name"] = function["name"]
                    produced.append(self._emit("tool_call.started", id=call_id, name=entry["name"]))
                if function.get("arguments"):
                    entry["arguments"] += function["arguments"]
                    produced.append(self._emit("tool_call.arguments.delta", id=call_id, text=function["arguments"]))
            self.finish_reason = choice.get("finish_reason") or self.finish_reason
            if chunk.get("usage"):
                self.usage.update(_usage(chunk))
            if self.finish_reason:
                produced.append(self._emit("message.completed", finish_reason=self.finish_reason))
            return produced
        if chunk.get("message"):
            message = chunk["message"]
            if message.get("content"):
                self.text.append(message["content"])
                produced.append(self._emit("text.delta", text=message["content"]))
            if chunk.get("done"):
                self.finish_reason = chunk.get("done_reason", "stop")
                self.usage = {"input_tokens": chunk.get("prompt_eval_count"), "output_tokens": chunk.get("eval_count"), "cached_input_tokens": chunk.get("prompt_eval_cached_count")}
                produced.append(self._emit("message.completed", finish_reason=self.finish_reason))
            return produced
        if chunk.get("candidates"):
            for part in ((chunk["candidates"][0] or {}).get("content", {}) or {}).get("parts", []) or []:
                if part.get("text"):
                    self.text.append(part["text"])
                    produced.append(self._emit("text.delta", text=part["text"]))
                if part.get("functionCall"):
                    call = part["functionCall"]
                    produced.append(self._emit("tool_call.completed", name=call.get("name"), arguments=call.get("args", {})))
            return produced
        return produced

    def finish(self) -> Dict[str, Any]:
        if self.error:
            status = "failed"
        elif self.finish_reason in {"length", "content_filter"}:
            status = "incomplete"
        elif self.tool_calls:
            status = "tool_call"
        else:
            status = "completed"
        output: List[Dict[str, Any]] = []
        if self.text:
            output.append({"type": "text", "text": "".join(self.text)})
        for call in self.tool_calls.values():
            arguments: Any = call["arguments"]
            try:
                arguments = json.loads(arguments)
            except (TypeError, ValueError):
                pass
            output.append({"type": "tool_call", "id": call.get("id"), "name": call.get("name"), "arguments": arguments})
        return {"request_id": self.request_id, "status": status, "output": output, "finish_reason": self.finish_reason, "usage": self.usage, "error": self.error, "events": self.events}


__all__ = [
    "NormalizedRequest",
    "NormalizationError",
    "StreamNormalizer",
    "SUPPORTED_ADAPTERS",
    "ADAPTER_ALIASES",
    "canonical_json",
    "classify_error",
    "make_idempotency_key",
    "normalize_request",
    "normalize_response",
    "retry_decision",
]
