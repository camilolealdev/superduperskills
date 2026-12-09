---
name: dependency-risk-audit
description: Audit dependencies, plugins, MCP servers, skills, and lockfiles for provenance, version pinning, permissions, vulnerabilities, license compatibility, and update risk. Use before adding or upgrading external components.
---

# Dependency Risk Audit

Evaluate the whole dependency path, including install-time and agent-time behavior.

## Workflow

1. Inventory direct, transitive, runtime, development, and agent-facing dependencies.
2. Record exact versions, integrity hashes, source repositories, release history, maintainers, license, and support status.
3. Check advisories, malicious-package signals, lifecycle scripts, network access, secrets, filesystem scope, and data egress.
4. Compare the capability against a standard-library, existing-dependency, or local alternative.
5. Assign risk and controls: pin, sandbox, allowlist, mirror, monitor, or reject.
6. Define update cadence, diff review, rollback, and verification evidence.

## Guardrails

- Do not install an unreviewed package to inspect it.
- Prefer immutable references and lockfiles; document any unavoidable floating dependency.
- Treat license uncertainty as a release blocker until resolved.
