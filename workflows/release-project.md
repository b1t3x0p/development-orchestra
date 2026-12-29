---
description: "Final release readiness gate: changelog, version bump, security & QA verification, and @goal sign-off."
---

# /release-project

> **Workflow:** `/release-project` | **Primary Specialists:** `@release-manager`, `@code-reviewer`, `@security-auditor`, `@qa-tester`, `@goal`

## Input

Target / Task Description: **`{{input}}`**

If `{{input}}` is empty, inspect `.orchestra/GOAL.md` and `.orchestra/STATE.md` if present, or ask the user to state the target in one sentence before proceeding.

## Protocol

1. Confirm `python3 tools/orchestra_state.py validate` (if `.orchestra/` present), `@qa-tester`, `@security-auditor`, and `@code-reviewer` reports all show `PASS` / `APPROVE` with zero open blockers.
2. `@release-manager` updates `CHANGELOG.md`, bumps version, and runs pre-publish security scan (`scripts/security-scan.sh`).
3. `@goal` performs final verification of every `AC-*` in `.orchestra/GOAL.md` and records sign-off.

## Handoff & Persistence

Record completed phase outcomes, exact verification commands run, and next steps in `.orchestra/HANDOFFS.md` and `.orchestra/STATE.md`.
