# Website Reverse Engineering Blueprint — {{TARGET_URL}}

- **Analyst:** `@website-reverse-engineer`
- **Authorization Scope:** <Owned / Local / Staging / Explicitly Authorized>
- **Date:** <YYYY-MM-DD>

## 1. Technology Stack & Rendering

- **Frontend Framework:** <e.g., Next.js App Router / React / Vue / Static>
- **Bundler & Assets:** <Vite / Webpack / Turbopack>
- **Styling System:** <Tailwind CSS / CSS Modules / CSS-in-JS>
- **Hosting / CDN Headers:** <Redacted summary>

## 2. Design System Tokens

- **Colors:** `<canvas, surface, primary, accent, border>`
- **Typography:** `<font families, scale, weights>`
- **Layout & Breakpoints:** `<mobile / tablet / desktop>`

## 3. Route & Component Map

| Route | Rendering Mode | Key Components | Data Dependencies |
| :--- | :--- | :--- | :--- |
| `/` | SSR / SSG | Hero, Pricing, Nav | Public static |

## 4. Reconstructed API Surface (Secrets Redacted)

| Method | Endpoint | Auth | Request Shape | Response Shape |
| :--- | :--- | :--- | :--- | :--- |
| `GET` | `/api/v1/...` | Bearer / Cookie | Query params | JSON DTO |

## 5. Clean-Room Rebuild Plan

- Recommended architecture & gaps to clarify with `@solution-architect` and `@goal`.
