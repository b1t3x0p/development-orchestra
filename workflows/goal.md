---
description: "End-to-end goal-driven orchestration across all 11 specialist departments from kickoff to final @goal acceptance verification."
---

# /goal

> **Workflow:** `/goal` | **Primary Specialists:** `@goal`, `@orchestrator`, `@project-manager`, `@solution-architect`, `@ui-ux-designer`, `@database-architect`, `@backend-developer`, `@frontend-developer`, `@seo-master`, `@qa-tester`, `@security-auditor`, `@devops-engineer`, `@code-reviewer`

## Input

Target / Task Description: **`{{input}}`**

If `{{input}}` is empty, inspect `.orchestra/GOAL.md` and `.orchestra/STATE.md` if present, or ask the user to state the target in one sentence before proceeding.

## Execution Sequence (Mandatory 13-Stage Pipeline)

1. **`@goal` Kickoff:** Clarify ambiguity, write `.orchestra/GOAL.md` with numbered `AC-*` acceptance criteria and `Out of Scope` boundaries (`python3 tools/orchestra_state.py init --goal "<title>"`).
2. **`@project-manager` Planning:** Break `.orchestra/GOAL.md` into dependency-ordered tasks in `.orchestra/TASKS.json` with disjoint file ownership.
3. **`@solution-architect` + `@technical-lead` Design:** Lock tech stack, component boundaries, ADRs, and API/schema contracts before parallel build.
4. **`@ui-ux-designer` + `@design-system-engineer`:** Produce design tokens, wireframes, and WCAG 2.2 AA accessibility targets.
5. **`@database-architect` + `@postgresql-specialist`:** Design normalized schema, indexes, RLS policies, and migrations.
6. **`@backend-developer` + `@api-engineer` + `@authentication-specialist`:** Implement APIs, auth, webhooks, and integration tests (acquire file locks via `orchestra_state.py lock`).
7. **`@frontend-developer` + framework specialists:** Build responsive UI consuming locked API/design-token contracts (run in parallel with Step 6 once contracts are locked).
8. **`@seo-master` + `@technical-seo-specialist`:** Optimize public SSR pages, metadata, `sitemap.xml`, `robots.txt`, and JSON-LD.
9. **`@qa-tester` + `@playwright-specialist`:** Execute unit, integration, and E2E suites against every `AC-*` criterion.
10. **`@security-auditor` + `@secrets-auditor`:** Run independent OWASP Top 10, dependency, and secret scans. Fix any Critical/High blockers.
11. **`@devops-engineer` + `@docker-specialist`:** Prepare Dockerfiles, CI/CD, health checks, and deployment runbooks.
12. **`@code-reviewer`:** Perform adversarial final review across correctness, architecture, security, and maintainability.
13. **`@goal` Final Sign-Off:** Verify every `AC-*` in `.orchestra/GOAL.md` has fresh observed evidence in `.orchestra/HANDOFFS.md` before declaring completion.

## Handoff & Persistence

Record completed phase outcomes, exact verification commands run, and next steps in `.orchestra/HANDOFFS.md` and `.orchestra/STATE.md`.
