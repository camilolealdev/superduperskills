---
name: interaction-accessibility-contract
description: Define pointer, touch, keyboard, focus, reduced-motion, contrast, screen-reader, pause, and responsive behavior for interactive visualizations without relying on hover or color alone. Use when making an explainer inclusive; do not use as a generic accessibility audit without a visual interaction surface.
version: 1.0.0
license: MIT
tags: [accessibility, interactive, wcag, visualization]
---

# Interaction accessibility

Every pointer action needs a keyboard path; every color cue needs text, shape, or state; every animation needs pause/reduced-motion behavior; and every selected model state needs a concise live-region description. Keep focus visible, preserve order on small screens, avoid trapping focus, and provide a no-WebGL/no-script fallback. Test with keyboard-only navigation and a screen reader before relying on visual inspection.

