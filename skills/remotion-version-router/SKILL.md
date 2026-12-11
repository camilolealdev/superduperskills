---
name: remotion-version-router
description: Route Remotion tasks to the smallest official or local skill while checking installed package versions, Node compatibility, and upgrade boundaries. Use when creating, rendering, previewing, upgrading, or installing Remotion skills; do not use for unrelated React animation work.
version: 1.0.0
license: MIT
tags:
  - remotion
  - routing
  - versioning
  - react
---

# Remotion version-aware router

This local layer complements `remotion-best-practices`. It maps the public official skill router at [remotion-dev/remotion](https://github.com/remotion-dev/remotion/blob/main/packages/skills/README.md) to this repository’s offline catalog without copying upstream text.

## Resolve the project first

Read `package.json` and the lockfile before loading a specialist skill. Record the versions of `remotion`, `@remotion/*`, `react`, `react-dom`, Node, and the package manager. If no Remotion project exists, route to `remotion-create`; if the project is changing versions, route to `remotion-upgrade` before editing composition code.

## Route table

- composition/project setup → `remotion-create`
- React markup, timing, transitions, media, audio, or fonts → `remotion-markup`
- captions/transcription → `remotion-captions`
- Studio preview → `remotion-studio`
- render/export → `remotion-render`
- browser multimedia metadata/editing → `remotion-multimedia`
- interactive controls → `remotion-interactivity`
- maps/geographic scenes → `remotion-maps`
- SaaS, Player, Lambda, Cloudflare, or rendering infrastructure → `remotion-saas`
- API/version documentation lookup → `remotion-docs`
- upgrade or compatibility migration → `remotion-upgrade`
- explicit one-way conversion to HyperFrames → `remotion-to-hyperframes`

Load one route plus the minimum reference needed. Do not load every Remotion skill because the task mentions Remotion.

## Compatibility gate

Keep Remotion packages on a compatible version family, preserve the existing package manager, and identify breaking changes before changing `package.json`. If an official skill is installed from upstream, record its source/version in the project’s skill lock; if the network is unavailable, use the bundled route and state that freshness is unknown.

## Completion

Report the chosen route, detected versions, files changed, commands run, preview/render evidence, and any upgrade follow-up. A successful route decision is not proof that the video rendered.

