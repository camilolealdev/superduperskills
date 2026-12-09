---
name: model-fallback-cascade
description: Execute a bounded, provider-neutral retry and fallback cascade with idempotency, privacy-boundary preservation, and circuit-breaker protection.
---

# Model Fallback Cascade

Use after policy routing has produced an ordered set of eligible candidates.
The cascade may retry transient failures and move to the next candidate, but it
must never silently weaken quality, capability, privacy, residency, approval, or
side-effect constraints.

## Contract

```yaml
inputs:
  request_id: stable logical request identifier
  ordered_candidates: provider/model/endpoint records already gated by policy
  retry_policy: bounded retry and backoff settings
  side_effect_class: none|reversible|external|destructive
  idempotency_key: required for non-none side effects
outputs:
  status: succeeded|exhausted|blocked|needs_reconciliation
  attempts: redacted attempt records
  fallback_count: integer
stop_conditions:
  - ambiguous external outcome without reconciliation
  - privacy or residency boundary would change
  - retry or latency budget exhausted
  - missing authorization or idempotency support
side_effects: external
provider_neutral: true
```

Retries are allowed for transport failures, timeouts before acceptance, rate
limits, temporary overload, and transient server failures. Authentication,
invalid input, policy violations, schema failures, and user cancellation are
not retried. A timeout after acceptance or after a tool call is ambiguous:
reconcile first and never issue a blind duplicate.

Every attempt uses the same logical request ID and a stable idempotency key.
Circuit state is tracked per candidate. Only transient availability failures
affect the circuit; user, policy, schema, and authorization errors do not.

Never persist raw prompts, credentials, tool arguments, or sensitive outputs in
the cascade trace. The cascade does not declare task success; downstream schema,
evidence, safety, and side-effect verification remain mandatory.
