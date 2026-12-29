---
description: "Design and implement versioned REST, GraphQL, or WebSocket APIs with OAuth/JWT and RBAC."
---

# /build-api

> **Workflow:** `/build-api` | **Primary Specialists:** `@api-engineer`, `@authentication-specialist`, `@backend-developer`, `@api-documentation-engineer`

## Input

Target / Task Description: **`{{input}}`**

If `{{input}}` is empty, inspect `.orchestra/GOAL.md` and `.orchestra/STATE.md` if present, or ask the user to state the target in one sentence before proceeding.

## Protocol

1. `@api-engineer` authors OpenAPI 3.1 / GraphQL contract + RFC 9457 error schemas.
2. `@authentication-specialist` implements OAuth 2.1/OIDC, JWT verification, RBAC/tenant isolation, and rate limiting.
3. `@api-documentation-engineer` generates live docs and curl examples; `@integration-tester` verifies 2xx/4xx/401/403 paths.

## Handoff & Persistence

Record completed phase outcomes, exact verification commands run, and next steps in `.orchestra/HANDOFFS.md` and `.orchestra/STATE.md`.
