#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Provider-neutral Runtime Core for SuperDuperSkills.

This module deliberately stops before making a remote model call.  It creates a
small, auditable execution plan and a ready-to-send context pack.  Provider
adapters can consume the plan without forcing every user to install an SDK.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence, Tuple

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


DEFAULT_PROFILES: Dict[str, Dict[str, Any]] = {
    "fast": {
        "quality_target": "medium",
        "max_skills": 4,
        "max_context_tokens": 2400,
        "max_tool_calls": 2,
        "allow_fallback": True,
        "require_evidence": False,
        "preferred_capabilities": ["fast", "structured_output"],
    },
    "balanced": {
        "quality_target": "high",
        "max_skills": 6,
        "max_context_tokens": 4200,
        "max_tool_calls": 4,
        "allow_fallback": True,
        "require_evidence": True,
        "preferred_capabilities": ["structured_output", "tool_calling"],
    },
    "quality": {
        "quality_target": "very_high",
        "max_skills": 8,
        "max_context_tokens": 7200,
        "max_tool_calls": 8,
        "allow_fallback": True,
        "require_evidence": True,
        "cross_model_review": True,
        "preferred_capabilities": ["reasoning", "structured_output", "tool_calling"],
    },
    "private": {
        "quality_target": "high",
        "max_skills": 6,
        "max_context_tokens": 4200,
        "max_tool_calls": 4,
        "allow_remote_models": False,
        "require_evidence": True,
        "preferred_capabilities": ["local", "structured_output"],
    },
    "offline": {
        "quality_target": "medium_high",
        "max_skills": 6,
        "max_context_tokens": 4200,
        "max_tool_calls": 4,
        "allow_remote_models": False,
        "disable_network": True,
        "require_evidence": True,
        "preferred_capabilities": ["local", "structured_output"],
    },
    "low-cost": {
        "quality_target": "medium",
        "max_skills": 4,
        "max_context_tokens": 2800,
        "max_tool_calls": 3,
        "allow_fallback": True,
        "semantic_cache": True,
        "prefix_cache": True,
        "require_evidence": True,
        "preferred_capabilities": ["cheap", "fast", "structured_output"],
    },
}


DEFAULT_PROVIDERS: Dict[str, Dict[str, Any]] = {
    "openai-compatible": {
        "kind": "openai-compatible",
        "endpoint_env": "OPENAI_BASE_URL",
        "api_key_env": "OPENAI_API_KEY",
        "models": ["configured-by-user"],
        "capabilities": ["structured_output", "tool_calling", "streaming"],
        "data_residency": "configured-by-user",
    },
    "anthropic": {
        "kind": "anthropic",
        "endpoint_env": "ANTHROPIC_BASE_URL",
        "api_key_env": "ANTHROPIC_API_KEY",
        "models": ["configured-by-user"],
        "capabilities": ["tool_calling", "streaming", "prompt_cache"],
        "data_residency": "configured-by-user",
    },
    "gemini": {
        "kind": "gemini",
        "endpoint_env": "GEMINI_BASE_URL",
        "api_key_env": "GEMINI_API_KEY",
        "models": ["configured-by-user"],
        "capabilities": ["structured_output", "tool_calling", "vision", "context_cache"],
        "data_residency": "configured-by-user",
    },
    "deepseek": {
        "kind": "deepseek",
        "endpoint_env": "DEEPSEEK_BASE_URL",
        "api_key_env": "DEEPSEEK_API_KEY",
        "models": ["configured-by-user"],
        "capabilities": ["reasoning", "tool_calling", "context_cache"],
        "data_residency": "configured-by-user",
    },
    "qwen": {
        "kind": "qwen",
        "endpoint_env": "DASHSCOPE_BASE_URL",
        "api_key_env": "DASHSCOPE_API_KEY",
        "models": ["configured-by-user"],
        "capabilities": ["structured_output", "tool_calling", "context_cache", "vision"],
        "data_residency": "configured-by-user",
    },
    "local": {
        "kind": "local",
        "endpoint_env": "LOCAL_LLM_BASE_URL",
        "api_key_env": "LOCAL_LLM_API_KEY",
        "models": ["ollama/configured-by-user", "vllm/configured-by-user"],
        "capabilities": ["local", "private", "structured_output"],
        "data_residency": "local",
    },
    "glm": {
        "kind": "glm",
        "endpoint_env": "ZHIPU_BASE_URL",
        "api_key_env": "ZHIPU_API_KEY",
        "models": ["configured-by-user"],
        "capabilities": ["structured_output", "tool_calling", "streaming", "reasoning"],
        "data_residency": "configured-by-user",
    },
    "mistral": {
        "kind": "mistral",
        "endpoint_env": "MISTRAL_BASE_URL",
        "api_key_env": "MISTRAL_API_KEY",
        "models": ["configured-by-user"],
        "capabilities": ["structured_output", "tool_calling", "streaming", "reasoning"],
        "data_residency": "configured-by-user",
    },
}


CAPABILITY_KEYS = {
    "text_input",
    "text_output",
    "context_tokens",
    "structured_output",
    "tool_calling",
    "vision",
    "audio_input_or_output",
    "audio_input",
    "audio_output",
    "streaming",
    "prompt_cache",
    "context_cache",
    "reasoning",
    "batch",
    "embeddings",
    "citations",
    "code_execution",
    "web_search",
    "local",
    "private",
}

CAPABILITY_ALIASES = {
    "audio": "audio_input_or_output",
    "audio_input_output": "audio_input_or_output",
    "json_schema": "structured_output",
    "function_calling": "tool_calling",
    "tools": "tool_calling",
}

PROVIDER_ALIASES = {
    "anthropic-compatible": "anthropic",
    "google-genai-compatible": "gemini",
    "qwen-dashscope": "qwen",
    "glm-zhipu": "glm",
    "zhipu": "glm",
    "ollama": "local",
    "vllm": "local",
    "ollama-vllm": "local",
}

SUPPORTED_ADAPTERS = {
    "openai-compatible",
    "anthropic-compatible",
    "google-genai-compatible",
    "custom-http",
    "local-process",
}


def _deep_merge(base: Dict[str, Any], override: Dict[str, Any]) -> Dict[str, Any]:
    result = dict(base)
    for key, value in override.items():
        if isinstance(result.get(key), dict) and isinstance(value, dict):
            result[key] = _deep_merge(result[key], value)
        else:
            result[key] = value
    return result


def _status(value: Any) -> str:
    if isinstance(value, bool):
        return "yes" if value else "no"
    if value is None:
        return "unknown"
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return "yes"
    text = str(value).strip().lower()
    if text in {"true", "yes", "supported", "available", "native", "explicit", "implicit"}:
        return "yes"
    if text in {"false", "no", "unsupported", "unavailable", "none"}:
        return "no"
    if text in {"conditional", "partial", "model-dependent", "model_dependent"}:
        return "conditional"
    if text in {"unknown", "unspecified", "configured-by-user", "configured_by_user"}:
        return "unknown"
    return "unknown"


class CapabilityRegistry:
    """Normalize, validate and resolve provider/model capability declarations."""

    def __init__(self, configured: Optional[Dict[str, Any]] = None) -> None:
        self.configured = configured or {}

    @staticmethod
    def _canonical_capability(name: str) -> str:
        normalized = name.strip().lower().replace("-", "_")
        return CAPABILITY_ALIASES.get(normalized, normalized)

    @classmethod
    def _normalize_capabilities(cls, raw: Any) -> Dict[str, Any]:
        if isinstance(raw, list):
            raw = {str(item): True for item in raw}
        if not isinstance(raw, dict):
            raw = {}
        result: Dict[str, Any] = {}
        for key, value in raw.items():
            canonical = cls._canonical_capability(str(key))
            if canonical == "languages":
                result[canonical] = {
                    "status": "yes" if isinstance(value, list) else "unknown",
                    "values": value if isinstance(value, list) else [],
                }
            elif canonical == "context_tokens" and isinstance(value, (int, float)):
                result[canonical] = {"status": "yes", "value": int(value)}
            elif canonical in {"prompt_cache", "context_cache"} and isinstance(value, str):
                result[canonical] = {
                    "status": "no" if value.lower() == "none" else _status(value),
                    "mode": value,
                }
            elif isinstance(value, dict):
                item = dict(value)
                item["status"] = _status(item.get("status", item.get("value")))
                result[canonical] = item
            else:
                result[canonical] = {"status": _status(value)}
        return result

    @classmethod
    def _normalize_entry(cls, name: str, raw: Dict[str, Any]) -> Dict[str, Any]:
        entry = dict(raw)
        entry["id"] = str(entry.get("id", name))
        entry["adapter"] = entry.get("adapter", entry.get("kind", "custom-http"))
        entry["enabled"] = bool(entry.get("enabled", True))
        capabilities = cls._normalize_capabilities(entry.get("capabilities", {}))
        residency = entry.get("residency", entry.get("data_residency"))
        if residency is None:
            residency = capabilities.get("residency", {}).get("value", "unknown")
        entry["residency"] = residency
        if not entry.get("auth"):
            api_key_env = entry.get("api_key_env")
            entry["auth"] = {
                "mode": "api_key_ref" if api_key_env else "none",
                **({"api_key_env": api_key_env} if api_key_env else {}),
            }
        entry["capabilities"] = capabilities
        models = entry.get("models", [])
        if isinstance(models, dict):
            models = [{"id": model_id, **(model or {})} for model_id, model in models.items()]
        elif isinstance(models, list):
            models = [item if isinstance(item, dict) else {"id": str(item)} for item in models]
        else:
            models = []
        entry["models"] = models
        return entry

    def providers(self) -> Dict[str, Dict[str, Any]]:
        raw: Dict[str, Dict[str, Any]] = {
            name: dict(data) for name, data in DEFAULT_PROVIDERS.items()
        }
        for name, data in self.configured.items():
            if not isinstance(data, dict):
                continue
            provider_id = str(data.get("id", name))
            raw[provider_id] = _deep_merge(raw.get(provider_id, {}), data)
        return {
            name: self._normalize_entry(name, data)
            for name, data in raw.items()
        }

    def resolve(self, provider: str, model: Optional[str] = None) -> Dict[str, Any]:
        providers = self.providers()
        provider_id = provider if provider in providers else PROVIDER_ALIASES.get(provider, provider)
        entry = providers.get(provider_id)
        if not entry:
            return {
                "name": provider,
                "provider_id": provider,
                "model_id": model or "unknown",
                "status": "blocked",
                "reason": "unknown_provider",
                "capabilities": {},
            }
        selected_model: Dict[str, Any] = {}
        model_id = model or "configured-by-user"
        for candidate in entry.get("models", []):
            if str(candidate.get("id")) == model_id:
                selected_model = candidate
                break
        capabilities = self._normalize_capabilities(entry.get("capabilities", {}))
        model_capabilities = self._normalize_capabilities(selected_model.get("capabilities", {}))
        capabilities = _deep_merge(capabilities, model_capabilities)
        return {
            **entry,
            "name": provider_id,
            "provider_id": provider_id,
            "model_id": str(selected_model.get("id", model_id)),
            "capabilities": capabilities,
            "status": "available" if entry.get("enabled", True) else "disabled",
        }

    @staticmethod
    def capability_status(provider: Dict[str, Any], capability: str) -> str:
        value = provider.get("capabilities", {}).get(capability)
        if isinstance(value, dict):
            return str(value.get("status", "unknown"))
        return _status(value)

    def required_for_task(self, task: str) -> List[str]:
        text = task.lower()
        requirements: List[str] = []
        patterns = {
            "vision": r"\b(vision|image|imagen|screenshot|foto|visual)\b",
            "audio_input_or_output": r"\b(audio|voice|voz|transcrib|speech)\b",
            "structured_output": r"\b(json|schema|structured|estructurad)\b",
            "tool_calling": r"\b(tool|function.call|herramienta|function calling)\b",
            "reasoning": r"\b(reasoning|think|razonamiento|deep research)\b",
        }
        for capability, pattern in patterns.items():
            if re.search(pattern, text):
                requirements.append(capability)
        return requirements

    def select(
        self,
        profile: Dict[str, Any],
        requirements: Sequence[str] = (),
        requested: Optional[str] = None,
    ) -> Dict[str, Any]:
        candidates: List[Tuple[int, str, Dict[str, Any], List[str]]] = []
        providers = self.providers()
        requested_id = requested if requested in providers else PROVIDER_ALIASES.get(requested or "")
        for name, raw in providers.items():
            if requested_id and name != requested_id:
                continue
            provider = self.resolve(name)
            missing = [
                capability
                for capability in requirements
                if self.capability_status(provider, capability) != "yes"
            ]
            residency = str(provider.get("residency", "unknown"))
            if not provider.get("enabled", True):
                missing.append("provider_disabled")
            if profile.get("allow_remote_models") is False and residency not in {"local", "localhost"}:
                missing.append("private_residency_required")
            if missing:
                continue
            preferred = profile.get("preferred_capabilities", [])
            score = sum(
                4 for capability in requirements
                if self.capability_status(provider, capability) == "yes"
            )
            score += sum(
                2 for capability in preferred
                if self.capability_status(provider, capability) == "yes"
            )
            if residency in {"local", "localhost"} and profile.get("allow_remote_models") is False:
                score += 10
            candidates.append((score, name, provider, missing))
        if not candidates:
            return {
                "name": requested or "unconfigured",
                "status": "blocked",
                "reason": "no_provider_satisfies_policy_or_capabilities",
                "required_capabilities": list(requirements),
                "capabilities": {},
            }
        _, _, selected, _ = max(candidates, key=lambda item: (item[0], item[1] == "openai-compatible"))
        return selected

    def validate(self) -> Dict[str, Any]:
        errors: List[str] = []
        warnings: List[str] = []
        for name, provider in self.providers().items():
            if not re.fullmatch(r"[a-z0-9][a-z0-9-]{1,62}", str(provider.get("id", name))):
                errors.append(f"{name}: invalid provider id")
            if provider.get("adapter") not in SUPPORTED_ADAPTERS:
                errors.append(f"{name}: unsupported adapter {provider.get('adapter')}")
            if not isinstance(provider.get("auth"), dict) or not provider["auth"].get("mode"):
                errors.append(f"{name}: auth.mode is required")
            for capability in ("text_input", "text_output", "context_tokens", "structured_output", "tool_calling", "languages"):
                if capability not in provider.get("capabilities", {}):
                    warnings.append(f"{name}: missing capability declaration {capability}")
            for model in provider.get("models", []):
                if not model.get("id"):
                    errors.append(f"{name}: model id is required")
            if self._contains_secret(provider):
                errors.append(f"{name}: literal secret-like value detected")
        return {
            "status": "PASSED" if not errors else "FAIL",
            "errors": errors,
            "warnings": warnings,
            "provider_count": len(self.providers()),
        }

    @classmethod
    def _contains_secret(cls, value: Any, key: str = "") -> bool:
        if isinstance(value, dict):
            return any(cls._contains_secret(item, str(child_key)) for child_key, item in value.items())
        if isinstance(value, list):
            return any(cls._contains_secret(item, key) for item in value)
        if not isinstance(value, str):
            return False
        key_name = key.lower()
        allowed_reference = key_name.endswith("_env") or key_name in {"external_secret_ref", "source"}
        secret_key = (
            key_name.endswith("_key")
            or key_name.endswith("_token")
            or key_name.endswith("_secret")
            or key_name in {"password", "authorization", "api_key", "token", "secret"}
        )
        return secret_key and not allowed_reference and value not in {"unknown", "configured-by-user"}


def estimate_tokens(value: str) -> int:
    """Conservative, provider-neutral estimate; exact counts belong to adapters."""
    return max(1, (len(value) + 3) // 4)


def _scalar(value: str) -> Any:
    value = value.strip()
    if not value:
        return None
    if (value.startswith("\"") and value.endswith("\"")) or (
        value.startswith("'") and value.endswith("'")
    ):
        return value[1:-1]
    if value.lower() in {"true", "false"}:
        return value.lower() == "true"
    if value.lower() in {"null", "none"}:
        return None
    try:
        return float(value) if "." in value else int(value)
    except ValueError:
        pass
    if value.startswith("[") or value.startswith("{"):
        try:
            return json.loads(value)
        except json.JSONDecodeError:
            pass
    return value


def parse_frontmatter(text: str) -> Dict[str, Any]:
    """Parse the small metadata subset used by SKILL.md, including block text."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    metadata: Dict[str, Any] = {}
    index = 1
    while index < len(lines):
        line = lines[index]
        if line.strip() == "---":
            break
        if not line.strip() or line.lstrip().startswith("#") or ":" not in line:
            index += 1
            continue
        key, raw = line.split(":", 1)
        raw = raw.strip()
        if raw in {">", ">-", "|", "|-"}:
            chunks = []
            index += 1
            while index < len(lines):
                continuation = lines[index]
                if continuation.strip() == "---" or (continuation and not continuation[0].isspace()):
                    break
                if continuation.strip():
                    chunks.append(continuation.strip())
                index += 1
            separator = " " if raw.startswith(">") else "\n"
            metadata[key.strip()] = separator.join(chunks).strip()
            continue
        metadata[key.strip()] = _scalar(raw)
        index += 1
    return metadata


def _load_data(path: Path) -> Optional[Dict[str, Any]]:
    if not path.is_file():
        return None
    try:
        if path.suffix.lower() == ".json":
            data = json.loads(path.read_text(encoding="utf-8"))
        else:
            try:
                import yaml  # type: ignore

                data = yaml.safe_load(path.read_text(encoding="utf-8"))
            except ImportError:
                return None
        return data if isinstance(data, dict) else None
    except (OSError, ValueError, TypeError):
        return None


class RuntimeCore:
    """Build deterministic runtime plans without provider-specific SDKs."""

    def __init__(self, root: Optional[Path] = None) -> None:
        self.root = Path(root or Path(__file__).resolve().parents[1])
        skill_candidates = [
            self.root / "skills",
            Path.cwd() / "skills",
            Path.home() / ".superduperskills" / "repo" / "skills",
            Path.home() / ".claude" / "skills",
        ]
        self.skills_dir = next((path for path in skill_candidates if path.is_dir()), skill_candidates[0])
        self.config_dir = self.root / "config"
        self.profile_data = self._load_named("profiles", "profiles") or {}
        self.policy_data = self._load_named("policies", "policies") or {}
        self.provider_data = self._load_named("providers", "providers") or {}
        self.registry = CapabilityRegistry(self.provider_data)

    def _load_named(self, stem: str, key: str) -> Dict[str, Any]:
        for suffix in (".yaml", ".yml", ".json"):
            data = _load_data(self.config_dir / f"{stem}{suffix}")
            if data is not None:
                value = data.get(key, data)
                if isinstance(value, dict):
                    return value
                if isinstance(value, list):
                    return {
                        str(item.get("id", index)): item
                        for index, item in enumerate(value)
                        if isinstance(item, dict)
                    }
        return {}

    def profile(self, name: str) -> Dict[str, Any]:
        base = dict(DEFAULT_PROFILES.get(name, DEFAULT_PROFILES["balanced"]))
        configured = self.profile_data.get(name, {})
        if isinstance(configured, dict):
            base.update(configured)
            # Translate the human-readable YAML schema into the compact runtime
            # contract without requiring callers to know either representation.
            objectives = configured.get("objectives", {})
            budget = configured.get("budget", {})
            routing = configured.get("routing", {})
            cache = configured.get("cache", {})
            gates = configured.get("quality_gates", {})
            context = configured.get("context", {})
            if isinstance(objectives, dict) and objectives.get("quality"):
                base["quality_target"] = objectives["quality"]
            if isinstance(budget, dict):
                if budget.get("max_input_tokens"):
                    base["max_context_tokens"] = budget["max_input_tokens"]
                if budget.get("max_tool_calls") is not None:
                    base["max_tool_calls"] = budget["max_tool_calls"]
            if isinstance(routing, dict) and routing.get("allow_fallback") is not None:
                base["allow_fallback"] = routing["allow_fallback"]
            if isinstance(routing, dict):
                if routing.get("require_local") is True:
                    base["allow_remote_models"] = False
                if routing.get("disable_network") is True:
                    base["disable_network"] = True
            if isinstance(cache, dict):
                if cache.get("semantic") is not None:
                    base["semantic_cache"] = cache["semantic"]
                if cache.get("prefix") is not None:
                    base["prefix_cache"] = cache["prefix"]
            if isinstance(gates, dict):
                evidence = str(gates.get("evidence", "")).lower()
                base["require_evidence"] = evidence not in {"", "false", "none", "when_requested"}
            if isinstance(context, dict) and context.get("max_skill_pack_size"):
                base["max_skills"] = context["max_skill_pack_size"]
        base["name"] = name if name in DEFAULT_PROFILES or name in self.profile_data else "balanced"
        return base

    def providers(self) -> Dict[str, Dict[str, Any]]:
        return self.registry.providers()

    def _skill_documents(self) -> Iterable[Tuple[str, Path, Dict[str, Any], str]]:
        if not self.skills_dir.is_dir():
            return
        for path in sorted(self.skills_dir.glob("*/SKILL.md")):
            try:
                with path.open("r", encoding="utf-8", errors="ignore") as handle:
                    excerpt = handle.read(7000)
                yield path.parent.name, path, parse_frontmatter(excerpt), excerpt
            except OSError:
                continue

    @staticmethod
    def _terms(value: str) -> List[str]:
        return [term for term in re.findall(r"[\wÀ-ÿ]+", value.lower()) if len(term) > 2]

    def discover(self, task: str, requested: Sequence[str] = (), limit: int = 6) -> List[Dict[str, Any]]:
        task_terms = set(self._terms(task))
        requested_set = {item.strip() for item in requested if item.strip()}
        ranked: List[Tuple[int, Dict[str, Any]]] = []
        for name, path, meta, excerpt in self._skill_documents():
            haystack = " ".join(
                [name, str(meta.get("name", "")), str(meta.get("description", "")), excerpt[:1800]]
            ).lower()
            skill_terms = set(self._terms(haystack))
            overlap = len(task_terms.intersection(skill_terms))
            score = overlap * 10
            if name in requested_set:
                score += 1000
            if name in {"skill-routing-contract", "skill-pack-compiler"}:
                score += 3
            if score > 0:
                ranked.append(
                    (
                        score,
                        {
                            "name": name,
                            "path": str(path.relative_to(self.root)),
                            "description": str(meta.get("description", "")).strip(),
                            "score": score,
                        },
                    )
                )
        ranked.sort(key=lambda item: (-item[0], item[1]["name"]))
        selected: List[Dict[str, Any]] = []
        seen: set[str] = set()
        for _, item in ranked:
            if item["name"] in seen:
                continue
            selected.append(item)
            seen.add(item["name"])
            if len(selected) >= limit:
                break
        for name in requested_set:
            if name in seen:
                continue
            candidate = self.skills_dir / name / "SKILL.md"
            if candidate.is_file():
                selected.append({"name": name, "path": str(candidate.relative_to(self.root)), "score": 1000})
        return selected[:limit]

    def choose_provider(
        self,
        profile: Dict[str, Any],
        requested: Optional[str] = None,
        task: str = "",
    ) -> Dict[str, Any]:
        """Select a provider only after capability and privacy filtering."""
        requirements = self.registry.required_for_task(task)
        selected = self.registry.select(profile, requirements, requested)
        if selected.get("status") == "blocked":
            return {"name": selected.get("name", "unconfigured"), **selected}
        return selected

    def route_model(
        self,
        profile: Dict[str, Any],
        requested: Optional[str] = None,
        task: str = "",
    ) -> Dict[str, Any]:
        """Return an auditable routing decision without making a remote call."""
        requirements = self.registry.required_for_task(task)
        selected = self.registry.select(profile, requirements, requested)
        excluded = [
            {"provider_id": name, "reason": "not_selected_or_capability_mismatch"}
            for name in self.providers()
            if name != selected.get("name")
        ]
        return {
            "status": "selected" if selected.get("status") != "blocked" else "blocked",
            "selected": selected,
            "required_capabilities": requirements,
            "excluded": excluded,
            "policy_snapshot": {
                "profile": profile.get("name", "balanced"),
                "allow_remote_models": profile.get("allow_remote_models", True),
                "unknown_capability_action": "stop",
            },
        }

    def compile_context(self, task: str, selected: Sequence[Dict[str, Any]], profile: Dict[str, Any]) -> Tuple[str, Dict[str, Any]]:
        max_tokens = int(profile.get("max_context_tokens", 4200))
        parts = [
            "# SuperDuperSkills Runtime Pack",
            f"Profile: {profile.get('name', 'balanced')}",
            "Use only the instructions relevant to the task. Preserve facts, numbers, constraints and requested format.",
            f"Task: {task.strip()}",
            "",
        ]
        used = estimate_tokens("\n".join(parts))
        included: List[str] = []
        skipped: List[str] = []
        hashes: set[str] = set()
        for item in selected:
            path = self.root / item["path"]
            try:
                content = path.read_text(encoding="utf-8", errors="ignore")
            except OSError:
                skipped.append(item["name"])
                continue
            normalized = re.sub(r"\s+", " ", content).strip()
            digest = hashlib.sha256(normalized.encode("utf-8")).hexdigest()
            if digest in hashes:
                skipped.append(item["name"])
                continue
            hashes.add(digest)
            remaining = max_tokens - used
            if remaining <= 80:
                skipped.append(item["name"])
                continue
            # Keep progressive disclosure: metadata plus only the body that fits.
            budget_chars = max(400, min(len(content), remaining * 4))
            snippet = content[:budget_chars].rstrip()
            candidate = f"## Skill: {item['name']}\n{snippet}\n"
            candidate_tokens = estimate_tokens(candidate)
            if used + candidate_tokens > max_tokens:
                skipped.append(item["name"])
                continue
            parts.append(candidate)
            used += candidate_tokens
            included.append(item["name"])
        if profile.get("require_evidence"):
            parts.extend(
                [
                    "## Quality gate",
                    "Separate verified facts from assumptions. Cite or point to evidence when available.",
                    "If the contract cannot be verified, state the gap and stop instead of inventing certainty.",
                ]
            )
        context = "\n".join(parts).strip() + "\n"
        return context, {"estimated_tokens": estimate_tokens(context), "included": included, "skipped": skipped}

    def plan(
        self,
        task: str,
        profile_name: str = "balanced",
        requested_skills: Sequence[str] = (),
        provider: Optional[str] = None,
    ) -> Dict[str, Any]:
        profile = self.profile(profile_name)
        selected = self.discover(task, requested_skills, int(profile.get("max_skills", 6)))
        chosen_provider = self.choose_provider(profile, provider, task)
        routing = self.route_model(profile, provider, task)
        context, context_stats = self.compile_context(task, selected, profile)
        return {
            "version": "runtime-core-v1",
            "task": task.strip(),
            "profile": profile,
            "provider": chosen_provider,
            "routing": routing,
            "requirements": self.registry.required_for_task(task),
            "registry": self.registry.validate(),
            "skills": selected,
            "context": context,
            "context_stats": context_stats,
            "budget": {
                "max_context_tokens": int(profile.get("max_context_tokens", 4200)),
                "estimated_context_tokens": context_stats["estimated_tokens"],
                "max_tool_calls": int(profile.get("max_tool_calls", 4)),
            },
            "quality": {
                "target": profile.get("quality_target", "high"),
                "require_evidence": bool(profile.get("require_evidence", False)),
                "cross_model_review": bool(profile.get("cross_model_review", False)),
            },
            "cache_policy": {
                "semantic_cache": bool(profile.get("semantic_cache", False)),
                "prefix_cache": bool(profile.get("prefix_cache", True)),
                "provider_specific": True,
            },
        }

    def doctor(self) -> Dict[str, Any]:
        required = [
            "skill-routing-contract",
            "skill-pack-compiler",
            "config-profile-manager",
            "budget-aware-execution",
            "context-relevance-pruner",
            "provider-capability-registry",
            "provider-health-monitor",
            "local-model-fallback",
            "model-fallback-cascade",
            "model-policy-router",
            "structured-output-repair",
            "evidence-grounding-gate",
        ]
        checks = []
        for name in required:
            path = self.skills_dir / name / "SKILL.md"
            checks.append({"name": name, "ok": path.is_file(), "path": str(path)})
        checks.append({"name": "skills-directory", "ok": self.skills_dir.is_dir(), "path": str(self.skills_dir)})
        checks.append({"name": "config-directory", "ok": self.config_dir.is_dir(), "path": str(self.config_dir)})
        registry_report = self.registry.validate()
        checks.append({
            "name": "provider-capability-registry-valid",
            "ok": registry_report["status"] == "PASSED",
            "path": str(self.config_dir / "providers.yaml"),
            "errors": registry_report["errors"],
        })
        return {
            "status": "PASSED" if all(item["ok"] for item in checks) else "WARN",
            "checks": checks,
            "profiles": sorted(set(DEFAULT_PROFILES).union(self.profile_data)),
            "providers": sorted(self.providers()),
            "registry": registry_report,
        }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Provider-neutral SuperDuperSkills Runtime Core")
    sub = parser.add_subparsers(dest="command", required=True)

    plan = sub.add_parser("plan", help="Build a minimal skill/model/context plan")
    plan.add_argument("task", nargs="?", default="", help="Task to optimize")
    plan.add_argument("--profile", default="balanced", choices=sorted(DEFAULT_PROFILES))
    plan.add_argument("--provider", default=None)
    plan.add_argument("--skill", action="append", default=[])
    plan.add_argument("--json", action="store_true")

    doctor = sub.add_parser("doctor", help="Check Runtime Core prerequisites")
    doctor.add_argument("--json", action="store_true")
    return parser


def main(argv: Optional[Sequence[str]] = None) -> int:
    args = build_parser().parse_args(argv)
    core = RuntimeCore()
    if args.command == "doctor":
        result = core.doctor()
    else:
        task = args.task or sys.stdin.read().strip()
        if not task:
            print("A task is required as an argument or stdin.", file=sys.stderr)
            return 2
        result = core.plan(task, args.profile, args.skill, args.provider)
    if getattr(args, "json", False):
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"Runtime Core {result.get('version', 'doctor')} — {result.get('profile', {}).get('name', result.get('status', 'unknown'))}")
        if args.command == "plan":
            print(f"Provider: {result['provider']['name']}")
            print(f"Skills: {', '.join(item['name'] for item in result['skills']) or 'none'}")
            print(f"Context: {result['context_stats']['estimated_tokens']} estimated tokens")
            print("\n--- READY CONTEXT ---\n")
            print(result["context"])
        else:
            print(f"Checks: {sum(1 for item in result['checks'] if item['ok'])}/{len(result['checks'])} passed")
    return 0 if result.get("status", "PASSED") in {"PASSED", "WARN"} else 1


if __name__ == "__main__":
    raise SystemExit(main())
