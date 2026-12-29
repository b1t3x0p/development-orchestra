---
name: full-stack-saas-architecture
description: >-
  Use this skill when architecting or building complete full-stack web and SaaS
  applications with authentication, subscription billing, admin dashboards,
  multi-tenancy, and responsive UI.
---

# Full-Stack SaaS Architecture

> **Category:** `frontend` | **Origin:** Custom (Development Orchestra, MIT)
> **Complements:** `vercel/react-best-practices`, `GoogleChrome/modern-web-guidance`

## Activation Conditions

Activate for `/goal` or `/build-frontend` projects requiring multi-tenant SaaS architecture, auth + billing + admin dashboard + public marketing pages.

## Tool Requirements

- `read_file`, `write_file`, `edit_file`, `run_command`, `invoke_subagent`

## Step-by-Step Methodology

1. **Boundary Separation:** Separate public SSR/SSG marketing routes (SEO-indexed) from authenticated app routes (`/app/*`) and role-gated `/admin/*` routes.
2. **Contract-First Parallelism:** Lock `schema.sql`/ORM models and `openapi.yaml`/tRPC/TypeScript DTOs before `@frontend-developer` and `@backend-developer` work in parallel.
3. **Auth & Tenant Isolation:** Enforce session/JWT verification and `tenant_id`/`org_id` authorization server-side on every query and mutation.
4. **Subscription Lifecycle:** Model Stripe/billing state machine (`trialing -> active -> past_due -> canceled`) driven exclusively by signature-verified webhooks, never client redirects.
5. **Admin & Observability:** Include audit logs, tenant/user search, subscription status, health checks (`/healthz`), and error boundaries.
6. **Pinned Scrollytelling & WebGL Architecture (Interactive Sites):**
   - Use `overflow-x: clip` (never `overflow: hidden`) on `html, body` so `position: sticky` tracks work across all browsers.
   - Lock desktop `.sticky-viewport` frames to `height: 100vh; overflow: hidden` (releasing to `height: auto; overflow: visible` under `max-width: 767.98px`) to prevent adjacent section bleed.
   - Pair fixed WebGL canvases with transparent scene windows, synchronous optimistic UI updates (`COPY URL -> COPIED!`), deterministic LIFO GPU resource disposal, `prefers-reduced-motion` branches, and `html.no-webgl` CSS fallbacks (intercepting only `webgl*` contexts so 2D charts still draw).

## Output Expectations

Deliver `ARCHITECTURE.md` (with Mermaid diagram), locked DTO contracts, responsive UI shell, and passing build/typecheck logs.

## Safety Rules

- Never expose service-role keys, webhook secrets, or admin mutations to unauthenticated or non-admin clients.
