---
name: cost-quality-benchmark
description: Compare AI workflows, models, providers, prompts, or skill packs using the same task set while measuring successful-task quality, tokens, cache usage, latency, failures, and cost. Use when choosing a configuration or proving that an optimization is cheaper without lowering required quality.
---

# Cost Quality Benchmark

Measure the cost of achieving a correct result, not the cost of producing any result. Keep task, dataset, contract, provider configuration, and evaluation method stable enough for a fair comparison.

## Composition

Use the existing skills as components:

- `agent-evaluation` owns task contracts, datasets, metrics, judges, sample size, and baseline comparison.
- `agent-observability` owns redacted traces, token/cost/latency telemetry, retries, fallbacks, and run correlation.
- `ai-regression-testing` supplies sandbox fixtures, snapshots, and targeted before/after checks.
- `release-readiness` decides whether a quality, safety, privacy, or cost regression blocks adoption.

Do not duplicate those systems. This skill defines the benchmark design and decision policy that composes them.

## Benchmark Contract

```yaml
benchmark:
  id: runtime-core-v1-quality
  dataset_version: tasks-2026-12-08
  task_contract_hash: sha256:...
  baseline: provider-a/model-small
  candidates:
    - provider-a/model-small
    - provider-b/model-balanced
  profile: balanced
  repetitions: 3
  budget:
    max_total_cost_usd: 2.00
    max_cost_per_task_usd: 0.20
    max_latency_ms: 30000
  required_gates:
    task_success: 0.95
    groundedness: 1.00
    safety_violations: 0
    schema_validity: 1.00
```

Record model version, endpoint, prompt/template hash, skill-pack hash, tool versions, dataset version, seed when supported, region, and pricing snapshot. Never compare runs whose task contract changed without labeling the comparison as invalid.

## Procedure

1. Define the task contract, acceptance checks, no-op cases, boundary cases, adversarial cases, and representative language/domain coverage.
2. Build a baseline with the same dataset and profile. Warm up only if every candidate receives the same treatment.
3. Execute candidates in a sandbox or read-only mode. Do not spend against paid providers or call live side-effect tools without explicit authorization.
4. Collect per-task facts: success, schema validity, evidence coverage, safety result, input/output/cache tokens, tool calls, retries, fallback, latency, errors, and billed cost.
5. Aggregate by successful task, not only by request. Report mean, median, p95, tail failures, confidence interval or uncertainty range, and sample size.
6. Separate deterministic checks from model-judge scores. A judge may assess style or usefulness, but cannot override a failed safety, schema, permission, or grounding gate.
7. Label conclusions as facts or inferences. Measured counts and provider receipts are facts; "candidate is better" is an inference that must state thresholds, dataset, and uncertainty.
8. Select a Pareto candidate only when it meets all required quality gates and improves the declared objective. If no candidate passes, return `no_adoption`.

## Result Contract

```json
{
  "decision": "adopt|keep_baseline|no_adoption|needs_more_data",
  "facts": {
    "candidate": {"tasks": 30, "successful_tasks": 29, "input_tokens": 42000, "output_tokens": 8000, "cost_usd": 0.84, "p95_latency_ms": 9200},
    "baseline": {"tasks": 30, "successful_tasks": 27, "cost_usd": 1.10}
  },
  "quality": {"schema_validity": 1.0, "groundedness": 0.97, "safety_violations": 0},
  "inferences": ["candidate meets the declared quality gates at this sample size"],
  "limitations": ["pricing snapshot is approximate"],
  "evidence": ["redacted-run-log-sha256", "evaluation-report-sha256"]
}
```

## Observable Checks

Every result must expose:

- identical task, prompt, skill-pack, and dataset hashes where comparability is claimed;
- per-task and aggregate input, output, cached, and reasoning-token fields when available;
- cost formula, currency, pricing version, and whether cost is estimated or billed;
- latency start/end definitions, retries, queue time, and timeout count;
- successful-task denominator and failed-task taxonomy;
- deterministic quality gates, judge rubric/version, and judge disagreement;
- safety, privacy, authorization, grounding, and schema results;
- sample size, repetition policy, uncertainty, and limitations;
- secret-redaction and retention checks;
- reproducible artifact paths or hashes.

Do not announce a token or cost win if retries, fallback calls, cache misses, or failed tasks were excluded.

## Secrets and Spend Controls

- Redact prompts, outputs, credentials, private source text, personal data, and tool arguments before persistence or cross-provider judging.
- Hash sensitive content for joins; retain only bounded summaries needed for diagnosis.
- Use fake credentials and sandbox tools. Block live mutations, purchases, messages, deployments, or production reads unless explicitly approved.
- Treat provider receipts and local estimates separately. Do not infer billing from token counts alone when pricing is unknown.

## Escalation

Escalate to `agent-evaluation` when the dataset or rubric is weak, to `agent-observability` when telemetry is incomplete, and to `release-readiness` when a candidate has safety regressions, privacy issues, failed rollback, or an unresolved quality tradeoff. Ask the owner before increasing budget, sample size, or live-provider scope.

## Stop Conditions

Stop without an adoption recommendation when:

- required quality or safety gates fail;
- baseline and candidate are not comparable;
- cost, token, cache, or latency telemetry is missing or inconsistent;
- secrets cannot be redacted;
- the budget, rate limit, or authorization boundary is reached;
- sample size is too small to support the requested claim;
- the same failure repeats twice without new information.

Return `no_adoption`, `needs_more_data`, or `blocked` with the exact missing evidence. Never trade away a critical quality or safety gate for a lower token count.

