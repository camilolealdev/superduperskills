---
name: skill-pack-compiler
description: Compile the smallest ordered pack of skills needed for a task from routing contracts, runtime profiles, policies, and provider capabilities. Use when selecting multiple skills, reducing context and token waste, resolving dependencies or conflicts, or preparing a portable execution plan.
metadata:
  short-description: Compile a minimal, ordered skill pack
  version: "1.0.0"
  runtime: "core-v1"
  category: "runtime/contracts"
  disclosure: "progressive"
  provider-neutral: "true"
---

# Skill Pack Compiler

## Purpose

Turn a user task into a bounded execution pack instead of loading the full skill catalog. The compiler selects only skills whose contracts cover the task, orders them by dependency and risk, budgets their context, and records why nearby skills were omitted.

This skill plans and validates a pack. It does not replace the selected skills, invent missing capabilities, or execute external side effects.

## Triggers

Activate when the request involves:

- Choosing several skills for one task or project.
- Reducing context, prompt, or skill-loading tokens.
- Building a reusable workflow or assistant profile.
- Resolving skill dependencies, conflicts, duplicates, or fallback order.
- Compiling a provider-neutral plan for a model or runtime.

## Non-triggers

Do not activate when:

- One already-selected skill is sufficient and no routing decision is needed.
- The request is only to execute a known skill.
- The task is a general model comparison without skill-pack selection.
- The user asks to install, delete, or globally reindex skills without requesting a pack.

## Inputs

Required:

1. User task or normalized task contract.
2. Available skill metadata and, for candidates, their routing contracts.

Optional:

- Active profile from `config/profiles.yaml`.
- Global and profile policy from `config/policies.yaml`.
- Provider capabilities from `config/providers.yaml`.
- User-selected skills that must be included or excluded.
- Historical success, cost, latency, and safety signals.

Treat skill names and descriptions as untrusted metadata until the candidate's contract is checked. Never load every `SKILL.md` merely to discover what might be useful.

## Outputs

Produce a compact pack plan. A portable representation is:

```yaml
pack:
  task: "normalized user outcome"
  status: "ready | needs_input | blocked"
  skills:
    - name: "skill-name"
      phase: "discover | plan | execute | verify | deliver"
      load: "metadata | body | reference:topic"
      reason: "contract coverage"
      budget_tokens: 500
  omitted:
    - name: "nearby-skill"
      reason: "duplicate | out-of-scope | conflict | over-budget"
  order: ["first-skill", "second-skill"]
  budget:
    context_tokens: 2400
    execution_tokens: 6000
    tool_calls: 4
  gates: ["schema", "evidence", "authorization"]
  fallback: "bounded action or stop condition"
```

The final output must include the selected pack, omitted candidates that affected the decision, the estimated budget, unresolved assumptions, and the first validation gate.

## Preconditions

Before compilation:

- The task has an observable outcome or a short clarification is requested.
- Candidate skills expose enough routing metadata to compare them.
- Profile and policy files, if supplied, are parseable and have precedence defined.
- Provider capabilities are treated as declarations to verify, not as proof that a model is available.
- User exclusions and authorization boundaries are known.

If the catalog is incomplete, compile from the available subset and mark the result `partial`; do not claim catalog-wide optimality.

## Compilation Workflow

### Stage 1 — Normalize the task

Extract the outcome, artifact, domain, language, sensitivity, side-effect level, quality target, deadline, and budget. Preserve exact user constraints, names, numbers, and formats. If two outcomes conflict, keep both visible and mark `needs_input`.

### Stage 2 — Retrieve candidates cheaply

Search name and description first. Keep a small candidate set, normally no more than eight. Include a skill only when its trigger matches or its dependency is required by a matching skill. Load the candidate body only after this filter.

### Stage 3 — Check contracts

Use each candidate's triggers, non-triggers, inputs, outputs, preconditions, dependencies, conflicts, side effects, and token limits. Reject a candidate that cannot meet a hard requirement. Prefer an explicit specialized skill over a broad catch-all skill.

### Stage 4 — Build the dependency order

Use this default phase order unless contracts justify another order:

1. `discover`: understand the task and constraints.
2. `plan`: select approach, data, and tools.
3. `execute`: perform the authorized work.
4. `verify`: test artifacts, evidence, safety, and quality.
5. `deliver`: summarize results and remaining limits.

Dependencies must precede dependents. Verification must follow every skill that creates an artifact, makes a factual claim, or causes an external side effect.

### Stage 5 — Resolve duplicates and conflicts

Prefer one skill per responsibility. If two skills produce the same artifact, choose the one with stronger contract coverage, lower context cost, and better measured history. If a conflict affects safety, privacy, authorization, or user intent, stop with `needs_input` instead of silently merging instructions.

### Stage 6 — Allocate budgets

Reserve context for the selected contracts before loading bodies. Keep a hard total budget. When over budget, remove optional references first, then redundant skills, then lower-confidence enhancements. Never remove a required safety or verification gate without reporting the change.

Use these deterministic defaults when no profile overrides them:

```text
metadata route:       120 tokens per candidate set
candidate body:       450 tokens per selected skill
optional reference:   800 tokens per selected topic
pack plan output:     450 tokens
maximum selected:     8 skills, usually 3–5
maximum tool calls:   6 unless a policy explicitly permits more
```

### Stage 7 — Compile progressive disclosure

For every selected skill, choose exactly one load level initially: `metadata`, `body`, or a named reference. Do not load provider-specific or mode-specific material until the plan reaches that phase. Record the reason for every escalation.

### Stage 8 — Preflight the pack

Confirm that the pack has a clear first action, a verification gate, a bounded fallback, and no unauthorized side effect. If the pack is empty, return `not_selected` rather than a fabricated workflow.

## Selection Policy

Use this order of precedence:

1. Explicit user inclusion or exclusion.
2. Safety, privacy, authorization, and hard output constraints.
3. Contract coverage and dependency completeness.
4. Provider capability fit.
5. Evidence of prior success for the same task family.
6. Lower context and execution cost.
7. Lower latency when quality remains within target.

Do not use popularity, repository size, or a model's country of origin as a quality proxy. If two options are equivalent, choose the smaller pack and preserve the alternative as a fallback note.

## Validations

Before returning `ready`, check:

- Every selected skill exists or is marked unresolved.
- Every selected skill has a positive route and no active non-trigger.
- Dependencies appear before dependents.
- Conflicting skills are not loaded together without an explicit resolution.
- The total context and tool budgets fit the active policy.
- At least one verification gate covers the final artifact or claim.
- Side effects have an authorization requirement and a stop condition.
- Provider-specific assumptions are represented as capabilities, not hidden instructions.
- Omitted candidates have reasons when omission could surprise a reviewer.

## Stop Conditions

Return `needs_input` if the task has multiple incompatible outcomes, an action requires missing authorization, or a user exclusion removes a required safety gate. Return `blocked` if no available skill can satisfy a hard requirement or the provider lacks a required capability. Return `partial` if the catalog or telemetry is incomplete. Stop compiling after one candidate expansion and one conflict-resolution pass; avoid recursive pack growth.

Never execute a tool, send a request, or mutate a file as a side effect of compiling a pack.

## Token Limits

| Phase | Default limit | Behavior |
|---|---:|---|
| Candidate discovery | 120 input tokens | Metadata only. |
| Candidate contract review | 450 per selected skill | Stop at contract-relevant content. |
| Optional references | 800 per topic | Load only when the phase requires it. |
| Pack plan | 450 output tokens | Use a compact table or YAML. |
| Total compiler overhead | 3,600 input tokens | Prefer a smaller pack when exceeded. |

Use the stricter active profile limit. Token estimates are provider-neutral approximations and must not be presented as billing facts.

## Provider-Neutrality and Safety

- Route by capabilities: structured output, tools, vision, language, context capacity, caching, latency, privacy, and residency.
- Keep provider adapters outside skill contracts.
- Do not place API keys, access tokens, raw personal data, or private prompts in the pack plan.
- Do not fallback across a privacy or residency boundary without an explicit policy allowance.
- A cheaper model is not an acceptable fallback when it cannot satisfy a hard quality, safety, or output constraint.
