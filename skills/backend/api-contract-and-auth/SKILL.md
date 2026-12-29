---
name: api-contract-and-auth
description: >-
  Use this skill when designing REST, GraphQL, or WebSocket APIs, OAuth 2.1/JWT
  authentication, RBAC authorization, webhook verification, rate limiting, and
  RFC 9457 error contracts.
---

# API Contract & Authentication Engineering

> **Category:** `backend` | **Origin:** Custom (Development Orchestra, MIT)
> **Complements:** `addyosmani/api-and-interface-design`, `wshobson/api-design-principles`

## Activation Conditions

Activate during `/build-api`, `/build-backend`, or whenever defining service endpoints, auth flows, or webhook consumers.

## Tool Requirements

- `view_file`, `write_file`, `replace_file_content`, `run_command`

## Step-by-Step Methodology

1. **Contract Specification:** Define OpenAPI 3.1 / Zod / Pydantic schemas for request params, bodies, cursor pagination, and RFC 9457 (`application/problem+json`) errors.
2. **Authentication & Session Hygiene:**
   - Passwords hashed with Argon2id or bcrypt (cost >= 12).
   - Short-lived access JWTs (`<= 15m`) + rotating `HttpOnly; Secure; SameSite=Lax` refresh cookies, or OAuth 2.1 + PKCE.
   - Explicit algorithm allowlist (`RS256` / `EdDSA` / `HS256`), never `alg: none`.
3. **Authorization & Multi-Tenancy:** Check ownership/RBAC on every endpoint (`BOLA`/`IDOR` prevention).
4. **Resilience:** Enforce `Idempotency-Key` on payment/create mutations, sliding-window rate limiting, and raw-body HMAC verification on inbound webhooks.

## Output Expectations

Deliver OpenAPI spec, typed route handlers, auth middleware, and passing integration tests covering 2xx, 400, 401, 403, 404, and 429 paths.

## Safety Rules

- Never trust `user_id` or `role` from request bodies; derive actor identity exclusively from verified auth context.
