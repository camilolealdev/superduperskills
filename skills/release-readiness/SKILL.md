---
name: release-readiness
description: Run a risk-based release gate across requirements, tests, security, migrations, observability, documentation, rollback, and operational ownership. Use before shipping a feature, agent, skill, API, or deployment.
---

# Release Readiness

A release is ready when evidence covers the change's real failure modes.

## Gate

1. Confirm scope, acceptance criteria, owners, dependencies, and known deviations.
2. Verify build, unit/integration/e2e tests, migration rehearsal, compatibility, and rollback.
3. Review security, privacy, permissions, secrets, supply chain, and abuse cases.
4. Verify logs, metrics, traces, alerts, dashboards, runbooks, support handoff, and SLO impact.
5. Check docs, changelog, versioning, feature flags, rollout plan, and communication.
6. Classify each item as pass, fail, waived with owner/date, or not applicable with rationale.

## Decision

Block on critical failures, missing rollback for irreversible changes, unowned waivers, or unverifiable claims. Produce a short evidence index and explicit go/no-go decision.
