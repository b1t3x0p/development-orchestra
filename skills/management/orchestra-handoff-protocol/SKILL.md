---
name: orchestra-handoff-protocol
description: >-
  Use this skill when coordinating multiple specialist agents via shared
  .orchestra/ state files, dependency DAGs, file-ownership locks, and
  structured handoff records.
---

# Orchestra Handoff & Coordination Protocol

> **Category:** `management` | **Origin:** Custom (Development Orchestra, MIT)

## Activation Conditions

Activate whenever `@orchestrator` or any specialist agent reads, claims, executes, or hands off tasks in a multi-agent workflow.

## Shared State Layout (`.orchestra/`)

| File | Purpose | Owner |
| :--- | :--- | :--- |
| `.orchestra/GOAL.md` | Objectives, constraints, `AC-*` acceptance criteria | `@goal` |
| `.orchestra/STATE.md` | Current phase, active agents, blockers, decisions | `@orchestrator` |
| `.orchestra/TASKS.json` | Task DAG (`id`, `owner`, `depends_on`, `status`, `files`) | `@project-manager` / `@orchestrator` |
| `.orchestra/LOCKS.json` | Active file-path write locks preventing concurrent overwrites | `@orchestrator` |
| `.orchestra/HANDOFFS.md` | Append-only structured handoff reports with verification logs | All agents |

## Step-by-Step Methodology

1. **Dependency Check:** Only dispatch tasks whose `depends_on` list has status `done`.
2. **Parallel Fan-Out:** Dispatch independent tasks (disjoint `files` sets) in parallel.
3. **File Lock Acquisition:** Before an editing agent runs, record its owned file globs in `.orchestra/LOCKS.json`. Release on completion.
4. **Conflict Resolution:** If two specialists produce conflicting recommendations (e.g., schema vs API shape), `@orchestrator` convenes `@solution-architect` + `@technical-lead` and records the winning decision in `.orchestra/STATE.md`.
5. **Verified Handoff:** Every agent appends its structured task report (including exact verification commands run) to `.orchestra/HANDOFFS.md`.

## Safety Rules

- Never run two write-capable agents on overlapping file paths concurrently.
- Never silently drop a blocker reported by `@qa-tester`, `@security-auditor`, or `@code-reviewer`.
