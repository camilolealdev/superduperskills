---
name: agent-incident-review
description: Investigate failures, unsafe actions, prompt-injection events, and policy breaches in AI-agent runs. Use when reviewing a session trace, producing a postmortem, assigning root cause, or defining corrective controls.
---

# Agent Incident Review

Separate what the agent saw, decided, executed, and changed.

## Workflow

1. Preserve the timeline, run ID, model/tool versions, approvals, and affected artifacts.
2. Reconstruct the trusted and untrusted inputs at every step.
3. Classify the failure: instruction conflict, retrieval poisoning, tool misuse, authorization gap, integration fault, data quality, or human-process failure.
4. Identify the first causal divergence, not merely the last visible symptom.
5. Bound impact: data read, data changed, external side effects, credentials exposed, and users affected.
6. Define corrective actions with owners, tests, monitoring, rollback, and a due date.
7. Add a regression case that reproduces the incident without using production secrets.

## Guardrails

- Do not rerun destructive actions against production while investigating.
- Preserve evidence before editing prompts, policies, or logs.
- Avoid blame language; focus on control failures and verifiable facts.
