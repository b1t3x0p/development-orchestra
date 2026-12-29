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

- `view_file`, `write_file`, `replace_file_content`, `run_command`, `invoke_subagent`

## Step-by-Step Methodology

1. **Boundary Separation:** Separate public SSR/SSG marketing routes (SEO-indexed) from authenticated app routes (`/app/*`) and role-gated `/admin/*` routes.
2. **Contract-First Parallelism:** Lock `schema.sql`/ORM models and `openapi.yaml`/tRPC/TypeScript DTOs before `@frontend-developer` and `@backend-developer` work in parallel.
3. **Auth & Tenant Isolation:** Enforce session/JWT verification and `tenant_id`/`org_id` authorization server-side on every query and mutation.
4. **Subscription Lifecycle:** Model Stripe/billing state machine (`trialing -> active -> past_due -> canceled`) driven exclusively by signature-verified webhooks, never client redirects.
5. **Admin & Observability:** Include audit logs, tenant/user search, subscription status, health checks (`/healthz`), and error boundaries.

## Output Expectations

Deliver `ARCHITECTURE.md` (with Mermaid diagram), locked DTO contracts, responsive UI shell, and passing build/typecheck logs.

## Safety Rules

- Never expose service-role keys, webhook secrets, or admin mutations to unauthenticated or non-admin clients.
