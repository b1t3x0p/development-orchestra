# {{PROJECT_TITLE}} — Scrollytelling + Three.js Starter

Clean-room Astro 5 + Three.js + Tailwind CSS v4 scrollytelling starter:
- `src/pages/index.astro`: Sticky `.sticky-track` showcase dynamically importing `src/components/SceneCanvas.ts`.
- `ScrollTrackController.ts`: Live DOM-normalized scroll progress (`0..1`) + `applyTriplanarCylinderUVs`.
- `e2e.template.mjs`: Playwright 5-viewport (`1440px` to `320px`), `CLS <= 0.05`, accessibility, `scrollToTrackFraction`, and `html.no-webgl` harness.

## Quickstart
```bash
npm install
npm run dev
```
