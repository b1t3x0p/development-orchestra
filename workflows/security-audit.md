---
description: "Independent security audit covering OWASP Top 10, dependencies, secrets, auth, and security headers."
---

# /security-audit

> **Workflow:** `/security-audit` | **Primary Specialists:** `@security-auditor`, `@owasp-specialist`, `@dependency-security-auditor`, `@secrets-auditor`, `@authentication-security-specialist`

## Input

Target / Task Description: **`{{input}}`**

If `{{input}}` is empty, inspect `.orchestra/GOAL.md` and `.orchestra/STATE.md` if present, or ask the user to state the target in one sentence before proceeding.

## Protocol

1. `@secrets-auditor` scans workspace, `.env`, and git history (`scripts/security-scan.sh`).
2. `@dependency-security-auditor` runs CVE/license checks on manifests/lockfiles.
3. `@owasp-specialist` + `@authentication-security-specialist` audit access control, injection, CSRF, SSRF, and headers.
4. `@security-auditor` emits `SECURITY_AUDIT_REPORT.md` (`PASS` or `BLOCKED`).

## Handoff & Persistence

Record completed phase outcomes, exact verification commands run, and next steps in `.orchestra/HANDOFFS.md` and `.orchestra/STATE.md`.
