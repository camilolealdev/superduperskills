---
name: agent-observability
description: Instrument and audit AI-agent runs with traces, tool-call logs, latency, token, cost, and outcome signals. Use when making agents debuggable, measurable, production-ready, or accountable across multi-step workflows.
---

# Agent Observability

Make every consequential run explainable without capturing unnecessary sensitive data.

## Workflow

1. Define a run ID, parent/child spans, actor, task, model, and environment.
2. Trace each model turn and tool call with start/end time, status, sanitized arguments, result summary, retry count, and approval state.
3. Measure token usage, cost, queue time, tool latency, failure rate, fallback rate, and task outcome.
4. Correlate traces with artifacts, tests, user feedback, and deployment version.
5. Add alerts for repeated tool failures, authorization denials, cost spikes, latency SLO breaches, and unsafe output patterns.
6. Provide a redacted replay path that preserves enough evidence to reproduce the failure.

## Guardrails

- Redact secrets, credentials, private prompts, and personal data before persistence.
- Do not log raw tool output when a hash, type, size, or bounded summary is sufficient.
- Keep retention and access rules explicit; observability must not become a shadow data store.
