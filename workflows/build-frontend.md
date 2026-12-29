---
description: "Implement responsive, accessible frontend applications aligned with design tokens and API contracts."
---

# /build-frontend

> **Workflow:** `/build-frontend` | **Primary Specialists:** `@frontend-developer`, `@react-specialist`, `@nextjs-specialist`, `@typescript-expert`, `@tailwind-specialist`, `@web-performance-specialist`

## Input

Target / Task Description: **`{{input}}`**

If `{{input}}` is empty, inspect `.orchestra/GOAL.md` and `.orchestra/STATE.md` if present, or ask the user to state the target in one sentence before proceeding.

## Protocol

1. For new greenfield sites, inspect all 10 pre-built starter templates (`python3 tools/scaffold_site.py --list`) and scaffold the closest fit (`scrollytelling-astro-three`, `3d-product-configurator`, `webgl-shader-backdrop`, `webgl-fluid-gallery`, `webgl-particle-hero`, `webgl-bento-globe`, `webgl-creative-agency`, `saas-nextjs-app`, `agency-portfolio-motion`, or `docs-blog-mdx`) with `python3 tools/scaffold_site.py --template <id> --name <slug> --dest <dir>`.
2. Read locked `design-tokens.json` and `openapi.yaml` contracts; acquire write locks on `src/frontend/**` via `orchestra_state.py lock`.
3. Select matching framework specialist (`@nextjs-specialist`, `@astro-specialist`, `@threejs-specialist`, `@react-specialist`, `@vue-specialist`, `@angular-specialist`) + `@typescript-expert` + `@tailwind-specialist`.
4. Verify build, typecheck, lint, and browser rendering via `@web-performance-specialist` and release locks.

## Handoff & Persistence

Record completed phase outcomes, exact verification commands run, and next steps in `.orchestra/HANDOFFS.md` and `.orchestra/STATE.md`.
