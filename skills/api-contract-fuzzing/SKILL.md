---
name: api-contract-fuzzing
description: Fuzz REST, GraphQL, or RPC APIs from their schemas and contracts while preserving valid structure. Use when finding parser bugs, validation gaps, authorization mistakes, unexpected status codes, or compatibility regressions.
---

# API Contract Fuzzing

Start from the contract, then mutate one risk dimension at a time.

## Workflow

1. Load the OpenAPI, GraphQL, protobuf, or equivalent contract and identify auth, tenant, and state requirements.
2. Establish baseline happy paths and invariants for status, schema, headers, side effects, and idempotency.
3. Generate bounded mutations: missing fields, wrong types, extremes, duplicates, encodings, unknown fields, and conflicting values.
4. Add authorization cases across users, tenants, roles, and object ownership.
5. Run only against an authorized local or staging target with rate limits and safe fixtures.
6. Minimize failures into reproducible cases and update the contract, implementation, and regression suite.

## Guardrails

- Do not use production data or destructive endpoints without an explicit safe harness.
- Treat a 5xx, schema drift, data leak, or unauthorized success as a security-relevant finding.
