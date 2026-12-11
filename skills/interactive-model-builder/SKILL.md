---
name: interactive-model-builder
description: Build a deterministic framework-neutral state model where geometry, animation, readouts, captions, and accessibility announcements derive from one source of truth. Use for interactive simulations or explainers; do not use for static illustration.
version: 1.0.0
license: MIT
tags: [interactive, model, deterministic, accessibility]
---

# Interactive model contract

Prefer a small explicit contract:

```text
model.init(input)
model.step(dt, input)
model.deriveReadout()
model.deriveAccessibleDescription()
model.getSnapshot()
```

Keep units and bounds explicit, seed randomness, separate model time from render time, and make snapshots serializable. Verify that the same snapshot produces the same visual state, text, and accessible announcement. Do not let a component invent facts that are absent from the model.

