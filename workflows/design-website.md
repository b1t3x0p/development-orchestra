---
description: "Create responsive UI/UX design systems, wireframes, Figma specs, and WCAG 2.2 AA guidelines."
---

# /design-website

> **Workflow:** `/design-website` | **Primary Specialists:** `@ui-ux-designer`, `@product-designer`, `@design-system-engineer`, `@accessibility-expert`, `@responsive-design-specialist`

## Input

Target / Task Description: **`{{input}}`**

If `{{input}}` is empty, inspect `.orchestra/GOAL.md` and `.orchestra/STATE.md` if present, or ask the user to state the target in one sentence before proceeding.

## Protocol

1. Activate `ui-ux-pro-max`, `anthropics/frontend-design`, and `design-system-tokens-and-wcag`.
2. `@ui-ux-designer` + `@design-system-engineer` emit `design-tokens.json`, typography/color system, and component state matrix.
3. `@accessibility-expert` + `@responsive-design-specialist` validate contrast >= 4.5:1, keyboard navigation, and 320px–1440px layouts.

## Handoff & Persistence

Record completed phase outcomes, exact verification commands run, and next steps in `.orchestra/HANDOFFS.md` and `.orchestra/STATE.md`.
