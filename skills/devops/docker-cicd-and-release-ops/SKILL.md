---
name: docker-cicd-and-release-ops
description: >-
  Use this skill when containerizing applications with Docker, configuring
  Kubernetes/cloud deployments, building GitHub Actions CI/CD, setting up
  observability, or managing releases.
---

# Docker, CI/CD & Release Operations

> **Category:** `devops` | **Origin:** Custom (Development Orchestra, MIT)
> **Complements:** `addyosmani/ci-cd-and-automation`, `addyosmani/shipping-and-launch`, `wshobson/cicd-automation`

## Activation Conditions

Activate during `/deploy-project`, `/release-project`, or whenever writing Dockerfiles, Compose files, CI workflows, or monitoring configs.

## Tool Requirements

- `view_file`, `write_file`, `replace_file_content`, `run_command` (`docker`, `git`)

## Step-by-Step Methodology

1. **Hardened Containerization:**
   - Multi-stage build (builder -> slim/distroless runtime).
   - Non-root `USER`, `.dockerignore` excluding `.git`/`.env`/`node_modules`, explicit `HEALTHCHECK`.
2. **CI/CD Pipeline (GitHub Actions):**
   - Separate jobs: `lint-and-typecheck`, `unit-and-integration-tests`, `security-and-secrets-scan`, `build-and-smoke-test`.
   - Least-privilege `permissions: { contents: read }`.
3. **Observability & Graceful Shutdown:** Handle `SIGTERM`, expose `/healthz` + `/readyz`, emit structured JSON logs without secrets/PII.
4. **Release & Rollback:** Tag semantic version, update `CHANGELOG.md`, verify smoke checks post-deploy, document one-command rollback.

## Output Expectations

Deliver `Dockerfile`, `docker-compose.yml`, `.github/workflows/ci.yml`, `RUNBOOK.md`, and verified build/dry-run logs.

## Safety Rules

- Never bake secrets into Docker image layers (`ARG`/`ENV` secrets) or commit deployment credentials.
