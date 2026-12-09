---
name: skill-routing-contract
description: Define, inspect, or validate the activation contract of a skill so routing stays precise, portable, progressively disclosed, and safe across AI providers. Use when creating a skill, reviewing its triggers, reducing accidental loading, or checking that its inputs, outputs, limits, and stop conditions are explicit.
metadata:
  short-description: Validate a skill's routing and execution contract
  version: "1.0.0"
  runtime: "core-v1"
  category: "runtime/contracts"
  disclosure: "progressive"
  provider-neutral: "true"
---

# Skill Routing Contract

## Purpose

Create the smallest reliable contract that lets a runtime decide whether a skill should be considered, loaded, executed, escalated, or skipped. The contract is an interface: it must describe observable behavior without assuming a specific model family, vendor API, language, tool protocol, or orchestration framework.

Use this skill to design a new contract or audit an existing `SKILL.md`. Do not use it as a general prompt-improvement skill or as a substitute for executing the selected skill.

## Triggers

Activate when the request includes one or more of these intents:

- Create, revise, or audit a skill's triggers, boundaries, metadata, or execution contract.
- Decide whether a skill should be loaded for a task.
- Reduce accidental skill activation or unnecessary context loading.
- Make a skill portable between providers, agents, or local runtimes.
- Check that a skill exposes inputs, outputs, validation, token limits, and stop conditions.

## Non-triggers

Do not activate for:

- Ordinary task execution when the applicable skill contract is already known and valid.
- Generic prompt rewriting with no skill-routing or contract concern.
- Provider credential setup, secret rotation, deployment, or model benchmarking.
- A request to modify global catalogs or manifests unless that change is separately authorized.

## Inputs

Required:

1. The skill folder or proposed skill name.
2. The intended user task or routing scenario.

Optional:

- Existing `SKILL.md` content and nearby conventions.
- Runtime profile and policy limits.
- Provider capability information.
- Known conflicts, dependencies, or replacement skills.
- A validation command such as `quick_validate.py`.

If the skill path is unknown, locate it before judging the contract. Do not infer that a similarly named skill is interchangeable.

## Outputs

Return a contract review or a revised `SKILL.md` with these observable sections:

- `Triggers`: positive signals that justify consideration.
- `Non-triggers`: nearby requests that must remain out of scope.
- `Inputs`: required, optional, and sensitive inputs with formats.
- `Outputs`: artifacts, response format, and failure representation.
- `Preconditions`: facts that must be true before execution.
- `Workflow`: cheap routing first, then progressively disclosed execution detail.
- `Validations`: deterministic checks before declaring success.
- `Stop conditions`: when to stop, ask, refuse, or escalate.
- `Token limits`: bounded routing, body, and optional-reference budgets.
- `Provider neutrality`: assumptions that must not be tied to a vendor.

When reviewing rather than editing, report each missing or ambiguous item and the smallest corrective change.

## Required Contract Shape

Every Runtime Core v1 skill should be expressible using this provider-neutral shape, even if the shape is documented in Markdown rather than parsed as YAML:

```yaml
contract:
  intent: "one sentence describing the user outcome"
  triggers:
    explicit: ["skill name or explicit command"]
    semantic: ["observable task signal"]
  non_triggers: ["nearby request that should not activate"]
  inputs:
    required: ["input name and expected form"]
    optional: ["input name and default"]
    sensitive: ["input name and handling rule"]
  outputs:
    primary: "artifact or decision"
    format: "portable format"
    failure: "bounded diagnostic"
  preconditions: ["facts to check before work"]
  validations: ["checks that can falsify success"]
  stop_conditions: ["conditions for stop, ask, refuse, or escalate"]
  token_limits:
    route: 120
    body: 900
    references: 1200
    total: 2200
  side_effects: "none | reversible | external | destructive"
  provider_neutral: true
```

The shape is a design contract, not a request to add a parser or a new global manifest. Keep the actual skill readable to agents that do not implement this schema.

## Workflow

### Stage 1 — Cheap route

Use only the frontmatter name and description to decide whether the skill is a candidate. Prefer discriminating verbs and nouns over broad claims such as “helps with any task.” Do not load the full body for a clear non-match.

### Stage 2 — Boundary check

Read the body only after a positive route. Compare the task against both triggers and non-triggers. If the match is weak, report `not_selected` instead of forcing activation.

### Stage 3 — Contract audit

Check the required contract shape. Distinguish:

- Missing: the behavior is not specified.
- Ambiguous: two reasonable agents could make different decisions.
- Unsafe: the contract permits an unbounded or unauthorized action.
- Provider-specific: the contract assumes a model, endpoint, tool schema, or tokenization behavior that was not declared.

### Stage 4 — Disclosure plan

Keep the entrypoint limited to shared purpose, routing, hard constraints, and the default workflow. Move large provider tables, mode-specific examples, or detailed schemas to a reference only when that resource is genuinely needed. Do not create a reference merely to split a short skill.

### Stage 5 — Validation report

Report the route decision, contract gaps, token estimate, side-effect class, and recommended next action. If editing is authorized, change only the skill and its explicitly scoped resources.

## Validations

Before accepting a contract, verify all of the following:

1. The frontmatter `name` matches the directory name and uses lowercase hyphenated naming.
2. The description says what the skill does and when it applies; it does not advertise a catch-all capability.
3. At least one positive trigger and one relevant non-trigger exist.
4. Required inputs and output formats are concrete enough to test.
5. Preconditions do not assume hidden files, credentials, network access, or a particular provider.
6. Success has at least one observable assertion; a model's confidence is not sufficient.
7. Stop conditions cover missing information, failed validation, budget exhaustion, and unauthorized side effects.
8. Token limits are finite and identify whether they apply to routing, body, references, or the whole run.
9. Sensitive inputs are named and their persistence or redaction rule is explicit.
10. Dependencies and conflicts are named when they change routing decisions.

Run the repository's skill validator when editing is complete. A validator passing proves structure, not behavioral quality; retain this contract review as the quality check.

## Stop Conditions and Escalation

Stop and return `needs_input` when the intended outcome, required input, or authorization cannot be inferred without changing scope. Return `not_selected` when the match is weak. Return `blocked` when a required dependency or provider capability is absent. Escalate to a specialized security, evaluation, or provider skill when the task requires expertise outside this contract.

Never execute a side effect merely because a contract lists it. Authorization still belongs to the current user request and the active policy.

## Token Limits

Default limits for this skill are:

| Phase | Budget | Rule |
|---|---:|---|
| Metadata route | 120 tokens | Name, description, and task signal only. |
| Body audit | 900 tokens | Read only after a positive route. |
| Optional references | 1,200 tokens | Load only the relevant mode or provider section. |
| Contract report | 500 output tokens | Prefer a compact gap table. |
| Total working budget | 2,200 input tokens | Stop loading detail when the budget is reached. |

If a runtime profile supplies stricter limits, use the stricter value. Do not trade away security, authorization, or an explicit user constraint solely to save tokens.

## Provider-Neutrality Rules

- Describe capabilities such as structured output, tool calling, vision, context capacity, caching, or streaming; do not assume a vendor-specific parameter name.
- Treat token counts as estimates unless a provider tokenizer is explicitly available.
- Treat model names, endpoint URLs, authentication, residency, and rate limits as configuration data.
- If a provider cannot satisfy a required capability, route to a compatible provider or stop with a bounded diagnostic; do not silently pretend equivalence.
