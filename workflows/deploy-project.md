---
description: "Containerize, harden CI/CD pipelines, configure cloud/DNS/TLS, and execute staged deployments."
---

# /deploy-project

> **Workflow:** `/deploy-project` | **Primary Specialists:** `@devops-engineer`, `@docker-specialist`, `@kubernetes-engineer`, `@cicd-engineer`, `@deployment-engineer`, `@monitoring-engineer`

## Input

Target / Task Description: **`{{input}}`**

If `{{input}}` is empty, inspect `.orchestra/GOAL.md` and `.orchestra/STATE.md` if present, or ask the user to state the target in one sentence before proceeding.

## Protocol

1. `@docker-specialist` builds hardened non-root multi-stage container + `.dockerignore`.
2. `@cicd-engineer` configures lint/test/security CI gates; `@monitoring-engineer` configures health checks & telemetry.
3. `@deployment-engineer` verifies staging smoke tests and documents rollback before production rollout.

## Handoff & Persistence

Record completed phase outcomes, exact verification commands run, and next steps in `.orchestra/HANDOFFS.md` and `.orchestra/STATE.md`.
