---
name: design-system-tokens-and-wcag
description: >-
  Use this skill when designing UI tokens, Figma-to-code component specs,
  responsive layouts, and WCAG 2.2 AA accessibility compliance alongside
  ui-ux-pro-max and frontend-design.
---

# Design System Tokens & WCAG 2.2 Compliance

> **Category:** `design` | **Origin:** Custom (Development Orchestra, MIT)
> **Complements:** `ui-ux-pro-max`, `anthropics/frontend-design`, `addyosmani/accessibility-engineering`

## Activation Conditions

Activate when creating a new design system, auditing contrast/keyboard navigation, or translating wireframes into CSS variables and Tailwind theme tokens.

## Tool Requirements

- `read_file`, `write_file`, `edit_file`, Chrome DevTools MCP (`a11y-debugging`)

## Step-by-Step Methodology

1. **Semantic Token Layer:** Define W3C Design Tokens (`bg-canvas`, `bg-surface`, `text-primary`, `text-muted`, `accent-primary`, `border-subtle`, `status-success/warn/error`) instead of raw hex literals in components.
2. **Typography & Scale:** Pair at most two distinct font families (`--font-display`, `--font-sans`, `--font-mono`), clamp-based responsive type scale, and `< 75ch` reading measure.
3. **WCAG 2.2 AA Verification:**
   - Text contrast >= `4.5:1` (normal), `3:1` (large/UI icons).
   - Visible `:focus-visible` outlines (`>= 2px` high-contrast ring).
   - Interactive targets `>= 44x44px` on touch viewports.
   - Native `<button>`, `<a>`, `<dialog>`, `<label>` elements before ARIA attributes.
4. **Reduced Motion:** Wrap non-essential transitions and orbital/ring keyframe animations in `@media (prefers-reduced-motion: reduce)`.
5. **Scrollytelling Framing & Procedural Visuals:** Over live WebGL/video stages, preserve readable contrast via subtle vignette gradients or pill badges (`backdrop-filter: blur`), keep 3D focal objects unobstructed below/between frameless typography, and render original procedural `<canvas>` or SVG illustrations where photorealistic assets are restricted.

## Example & Output Expectations

Deliver `design-tokens.json`, `tokens.css` (CSS custom properties), component variant matrix, and a WCAG checklist with contrast measurements.

## Safety Rules

- Never rely on color alone to convey state (pair with icon/text).
- Never trap keyboard focus inside modals without `Escape` and close controls.
