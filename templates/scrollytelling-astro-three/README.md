# Scrollytelling + Three.js Starter Skeleton

Clean-room template modules for Astro + Three.js scrollytelling builds:
- `ScrollTrackController.ts`: Computes live DOM-normalized scroll progress (`0..1`) per pinned `.sticky-track` section.
- `e2e.template.mjs`: Playwright 5-viewport (`1440px` to `320px`), `scrollToTrackFraction`, real mouse wheel/hover checks, WebGL fallback (`html.no-webgl`), and `prefers-reduced-motion` harness.

Keep initial entry JS `<= 200 KB` gzipped by dynamically importing `ProductScene` and configuring `vite.build.rollupOptions.output.manualChunks` in `astro.config.mjs`.
