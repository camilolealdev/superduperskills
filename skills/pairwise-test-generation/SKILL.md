---
name: pairwise-test-generation
description: Generate compact pairwise or combinatorial test matrices from configuration dimensions, constraints, and expected outcomes. Use when many combinations exist and exhaustive testing is too expensive.
---

# Pairwise Test Generation

Cover interactions deliberately; do not confuse a smaller matrix with adequate coverage.

## Workflow

1. List factors, values, invalid values, defaults, and constraints.
2. Mark safety-critical or high-risk interactions that require 3-way or exhaustive coverage.
3. Generate a pairwise matrix with stable case IDs and a mapping from each pair to at least one case.
4. Add boundary, invalid, metamorphic, and representative real-world cases outside the generated matrix.
5. Execute in a deterministic order and report uncovered pairs and constraint exclusions.

## Guardrails

- Validate the generator with a tiny hand-checked fixture.
- Never discard a required combination simply to reduce case count.
- Keep generated cases reviewable; include factor values and expected invariants.
