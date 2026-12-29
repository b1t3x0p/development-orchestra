---
name: goal-control-and-scope
description: >-
  Use this skill at project kickoff and final acceptance to convert user requests
  into measurable objectives, SMART acceptance criteria, scope boundaries, and
  evidence-backed completion sign-off.
---

# Goal Control & Scope Governance

> **Category:** `management` | **Origin:** Custom (Development Orchestra, MIT)

## Activation Conditions

Activate at the start of every new project (`/goal`), whenever requirements change, and before final release sign-off.

## Step-by-Step Methodology

1. **Clarify Intent:** Extract core problem, target users, deployment target, constraints, and non-goals. Ask targeted questions if critical ambiguity blocks architecture.
2. **Define SMART Objectives & Acceptance Criteria:** Write `.orchestra/GOAL.md` with numbered, testable acceptance criteria (`AC-01`, `AC-02`, ...) — each specifying an exact verification method (test command, HTTP check, browser assertion, security scan).
3. **Lock Scope Boundaries:** Explicitly list `In Scope` and `Out of Scope (Deferred)` items to prevent feature creep across specialist agents.
4. **Final Verification Gate:** Before declaring completion, verify every `AC-*` against observed command/test outputs recorded in `.orchestra/HANDOFFS.md`. Reject unverified claims.

## Safety Rules

- Never sign off an acceptance criterion based on assumptions or skipped tests.
- Block unrequested features unless approved by the user and added to `.orchestra/GOAL.md`.
