---
name: agent-evaluation
description: Design and run evidence-based evaluations for AI agents, tool workflows, and multi-step tasks. Use when comparing agent versions, defining success metrics, building judge rubrics, or diagnosing regressions in quality, safety, cost, or latency.
---

# Agent Evaluation

Build the smallest evaluation that can falsify the intended behavior.

## Workflow

1. State the task contract, allowed tools, forbidden behaviors, and expected artifacts.
2. Create a representative dataset: happy paths, boundary cases, adversarial inputs, and a no-op case.
3. Choose measurable metrics: task success, groundedness, tool correctness, safety violations, latency, and cost.
4. Prefer deterministic checks for schemas, files, commands, and permissions; use an LLM judge only for qualitative dimensions.
5. Record model, prompt, tool versions, seed, environment, and failure traces.
6. Compare against a baseline and report confidence, sample size, and concrete failing examples.

## Guardrails

- Never mark a run successful from a judge score alone when an observable assertion is available.
- Keep evaluation data free of secrets and personal data.
- Treat regressions in safety or tool authorization as release blockers, even when aggregate quality improves.
