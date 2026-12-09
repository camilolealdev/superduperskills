---
name: agent-threat-model
description: Threat-model an AI agent, skill, MCP integration, or tool-using workflow. Use when mapping trust boundaries, prompt-injection paths, confused-deputy risks, data exfiltration, approval gates, or abuse cases before implementation.
---

# Agent Threat Model

Model the agent as a privileged intermediary exposed to hostile content.

## Workflow

1. Describe assets, actors, trust zones, entry points, tools, data flows, and consequential actions.
2. Mark every boundary where untrusted text becomes instructions, arguments, memory, or authorization.
3. Enumerate abuse cases: prompt injection, tool poisoning, confused deputy, excessive agency, data leakage, replay, denial of service, and supply-chain compromise.
4. Score likelihood and impact; prioritize controls that remove or constrain the capability.
5. Specify allowlists, schemas, isolation, approval gates, redaction, logging, rate limits, and recovery.
6. Convert high-risk threats into tests and monitoring rules.

## Output

Return an architecture sketch, threat register, prioritized mitigations, residual risk, and test plan. State assumptions explicitly.
