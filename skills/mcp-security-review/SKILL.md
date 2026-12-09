---
name: mcp-security-review
description: Audit an MCP server or tool catalog for excessive permissions, unsafe transport, input validation gaps, secret exposure, SSRF, prompt injection, and fail-open approvals. Use before connecting an MCP server or changing its tool schema.
---

# MCP Security Review

Review the server, its tools, and the trust boundary between agent, MCP, and upstream systems.

## Workflow

1. Identify package/version, transport, endpoint, authentication, dependencies, and execution identity.
2. Enumerate every tool, argument, output, side effect, data source, and required permission.
3. Test boundaries: malformed types, oversized input, path traversal, SSRF-like URLs, tenant crossing, replay, and error leakage.
4. Verify authentication, authorization, origin checks, TLS, timeouts, rate limits, and audit logs.
5. Check that human approval is required for irreversible or high-impact actions and cannot fail open.
6. Return a threat table with evidence, severity, exploitability, fix, and regression test.

## Guardrails

- Use a local fixture or staging target; never probe a third party without authorization.
- Keep secrets out of test payloads and reports.
- Prefer explicit tool allowlists over broad filesystem, network, or shell access.
