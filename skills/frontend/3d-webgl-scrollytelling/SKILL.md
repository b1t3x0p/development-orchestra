---
name: 3d-webgl-scrollytelling
description: >-
  Use this skill when building interactive 3D WebGL / Three.js product experiences
  combined with pinned sticky CSS scrollytelling tracks, damped cameras, procedural
  PBR materials, clean-room procedural canvas artwork, and accessible no-WebGL fallbacks.
---

# 3D WebGL & Scrollytelling Architecture

> **Category:** `frontend` | **Origin:** Custom (Development Orchestra, MIT)
> **Complements:** `@threejs-specialist`, `@motion-designer`, `website-reverse-engineering`

## Activation Conditions

Activate when building or reconstructing:
- Interactive 3D product showcases driven by page scroll (`ScrollAnimationController` + `CameraController`)
- Pinned scrollytelling sequences (`position: sticky` multi-screen runways with horizontal scrubs or staged reveals)
- Procedural Three.js geometry/materials (`LatheGeometry`, procedural `CanvasTexture`, shaders) with accessible `html.no-webgl` fallbacks

## Tool Requirements

- `read_file`, `write_file`, `edit_file`, `run_command` (Vite/Astro build + Playwright visual capture), `tools/visual_diff.py`, `tools/scaffold_site.py`

## Starter Templates (`templates/CATALOG.json`)

Bootstrap greenfield 3D sites immediately with `python3 tools/scaffold_site.py --template <id> --name <slug> --dest <dir>` (also exposed via the `site_scaffold` MCP tool):
- `scrollytelling-astro-three`: Sticky `.sticky-track` showcase (`Astro 5 + Three.js + Tailwind v4`) with `manualChunks`, `ScrollTrackController`, and `html.no-webgl`.
- `3d-product-configurator`: Interactive `OrbitControls` + `RoomEnvironment` PBR configurator with finish swatches and camera presets.
- `webgl-shader-backdrop`: Zero-dependency `<shader-backdrop>` Web Component with pointer/DPR uniforms (MIT `learosema/webgl-templates`).
- `webgl-fluid-gallery`: Scroll-inertia & cursor-ripple GLSL plane distortion grid.
- `webgl-particle-hero`: 4,000-particle GPU morphing field (`Sphere -> Torus -> Helix`) with glass HUD.
- `webgl-bento-globe`: Interactive 3D orbital globe embedded inside a responsive glass Bento Grid.
- `webgl-creative-agency`: Split editorial studio landing with GLSL Fresnel-displaced hero orb and interactive case rows.

## Step-by-Step Architecture & Standards

### 1. Sticky Scroll Choreography (CSS & DOM)
1. Use `overflow-x: clip` (NEVER `overflow: hidden`) on `html, body` so `position: sticky` remains active across Chrome, Firefox, and WebKit.
2. Wrap pinned beats in `.sticky-track` containers (`min-height: 190vh` to `260vh`) containing a `.sticky-viewport` child (`position: sticky; top: 0; height: 100vh; overflow: hidden` on desktop). Release `.sticky-viewport` to `height: auto; overflow: visible` under `@media (max-width: 767.98px)`.
3. Compute track progress `0..1` via `Math.min(1, Math.max(0, -rect.top / Math.max(1, rect.height - window.innerHeight)))` to trigger phase classes (`.is-tdm-phase`, `.is-loupe-phase`) or scrub horizontal tracks cleanly.

### 2. Three.js Scene & Geometry Hygiene
1. **DOM-Synchronized Stage Controller:** Measure live section bounding boxes (`getBoundingClientRect`) in `ScrollAnimationController` rather than hardcoded fractional thresholds that break on varying viewport heights. Smooth camera progress with exponential damping (`dt * 8`) in `ProductScene.tick`.
2. **Triplanar / Cylindrical UVs on Curved Bevels:** On `LatheGeometry` or extruded circular profiles, re-project planar XZ UVs on top/bottom caps (`|normal.y| >= 0.55`) and cylindrical `(atan2(z, x), y)` UVs on vertical/beveled rims (`|normal.y| < 0.55`) to eliminate radial streaks.
3. **Physical Flip & Stack Clearance:** Animate flip rotation around X/Z with dynamic ground lift (`Math.abs(Math.sin(theta)) * outerRadius + invertedThicknessOffset`) so objects clear the floor plane cleanly.
4. **Transparent Windows Over Fixed WebGL:** Leave hero, center review columns, encryption studio, sustainability split reveals, and footer overlays transparent (`background: transparent` or radial vignettes) over the fixed `#webgl-stage`, scoping opaque solid backgrounds strictly to `html.no-webgl`.
5. **LIFO Resource Teardown & Performance:** Dispose every geometry, material, texture, shadow map, `ResizeObserver`, and `requestAnimationFrame` ID in reverse acquisition order. Dynamically `import('../three/ProductScene')` and configure Vite `manualChunks` to keep initial entry bundles `<= 200 KB` gzipped.

### 3. Clean-Room Procedural Visuals & Accessibility
1. Replace proprietary photos/videos with crisp `<canvas>` / `<svg>` artwork generators (`posters.ts` pattern) rather than empty placeholder boxes or external hotlinks.
2. Detect WebGL availability strictly (`canvas.getContext('webgl2') || canvas.getContext('webgl')`), adding `html.no-webgl` on failure while leaving 2D `<canvas>` HUDs untouched.
3. Respect `@media (prefers-reduced-motion: reduce)` by disabling continuous rotation/floating loops and snapping camera lerps (`alpha = 1`).

## Output Expectations

Deliver modular `src/three/` components (`ProductScene`, `CameraController`, `ProductModel`, `LightingSystem`, `EnvironmentBackground`, `ScrollAnimationController`, `MouseInteractionController`), sticky track styles, Playwright screenshot verification (`>= 5` viewports), and WebGL fallback confirmation.

## Safety Rules

- Never fabricate 60 FPS measurements or visual parity claims without inspecting actual headless Playwright screenshots.
- Never hotlink third-party copyrighted media or copy external analytics/tracking identifiers.
