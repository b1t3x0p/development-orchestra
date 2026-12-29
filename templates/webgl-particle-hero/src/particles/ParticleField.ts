import * as THREE from 'three';

const COUNT = 4000;

const VERT = `
  attribute vec3 aTorus;
  attribute vec3 aHelix;
  uniform float u_mixA;
  uniform float u_mixB;
  uniform float u_time;
  uniform vec2 u_pointer;
  varying float vDepth;

  void main() {
    vec3 p01 = mix(position, aTorus, u_mixA);
    vec3 pos = mix(p01, aHelix, u_mixB);
    pos.x += u_pointer.x * 0.22 * sin(u_time + pos.y);
    pos.y += u_pointer.y * 0.22 * cos(u_time + pos.x);
    vec4 mv = modelViewMatrix * vec4(pos, 1.0);
    vDepth = clamp((-mv.z - 2.0) / 5.0, 0.0, 1.0);
    gl_PointSize = mix(4.0, 1.6, vDepth);
    gl_Position = projectionMatrix * mv;
  }
`;

const FRAG = `
  varying float vDepth;
  void main() {
    vec2 c = gl_PointCoord - vec2(0.5);
    if (dot(c, c) > 0.25) discard;
    vec3 col = mix(vec3(0.22, 0.74, 0.97), vec3(0.98, 0.45, 0.09), vDepth);
    gl_FragColor = vec4(col, 0.88);
  }
`;

export function mountParticleHero(canvas: HTMLCanvasElement) {
  const gl = canvas.getContext('webgl2') || canvas.getContext('webgl');
  if (!gl) {
    document.documentElement.classList.add('no-webgl');
    return null;
  }

  const renderer = new THREE.WebGLRenderer({ canvas, context: gl, antialias: true, alpha: true });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));

  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(45, 1, 0.1, 40);
  camera.position.z = 5.2;

  const sphere = new Float32Array(COUNT * 3);
  const torus = new Float32Array(COUNT * 3);
  const helix = new Float32Array(COUNT * 3);

  for (let i = 0; i < COUNT; i++) {
    const phi = Math.acos(1 - (2 * (i + 0.5)) / COUNT);
    const theta = Math.PI * (1 + Math.sqrt(5)) * i;
    sphere[i * 3] = 1.65 * Math.sin(phi) * Math.cos(theta);
    sphere[i * 3 + 1] = 1.65 * Math.sin(phi) * Math.sin(theta);
    sphere[i * 3 + 2] = 1.65 * Math.cos(phi);

    const u = (i / COUNT) * Math.PI * 2 * 37;
    const v = (i / COUNT) * Math.PI * 2;
    const R = 1.5;
    const r = 0.52;
    torus[i * 3] = (R + r * Math.cos(u)) * Math.cos(v);
    torus[i * 3 + 1] = (R + r * Math.cos(u)) * Math.sin(v);
    torus[i * 3 + 2] = r * Math.sin(u);

    const t = (i / COUNT) * Math.PI * 10 - Math.PI * 5;
    helix[i * 3] = Math.cos(t) * 1.4;
    helix[i * 3 + 1] = t * 0.18;
    helix[i * 3 + 2] = Math.sin(t) * 1.4;
  }

  const geometry = new THREE.BufferGeometry();
  geometry.setAttribute('position', new THREE.BufferAttribute(sphere, 3));
  geometry.setAttribute('aTorus', new THREE.BufferAttribute(torus, 3));
  geometry.setAttribute('aHelix', new THREE.BufferAttribute(helix, 3));

  const uniforms = {
    u_mixA: { value: 0 },
    u_mixB: { value: 0 },
    u_time: { value: 0 },
    u_pointer: { value: new THREE.Vector2(0, 0) },
  };
  const material = new THREE.ShaderMaterial({
    vertexShader: VERT,
    fragmentShader: FRAG,
    uniforms,
    transparent: true,
    depthWrite: false,
  });

  const points = new THREE.Points(geometry, material);
  scene.add(points);

  let targetA = 0;
  let targetB = 0;
  const pointerTarget = new THREE.Vector2(0, 0);
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  let rafId = 0;

  const onMove = (e: PointerEvent) => {
    pointerTarget.set(
      (e.clientX / Math.max(1, window.innerWidth)) * 2 - 1,
      -(e.clientY / Math.max(1, window.innerHeight)) * 2 + 1
    );
  };
  window.addEventListener('pointermove', onMove, { passive: true });

  const resize = () => {
    const w = window.innerWidth;
    const h = window.innerHeight;
    renderer.setSize(w, h, false);
    camera.aspect = w / Math.max(1, h);
    camera.updateProjectionMatrix();
  };
  resize();
  window.addEventListener('resize', resize, { passive: true });

  const start = performance.now();
  const loop = (now: number) => {
    const damp = reduced ? 1 : 0.06;
    uniforms.u_mixA.value += (targetA - uniforms.u_mixA.value) * damp;
    uniforms.u_mixB.value += (targetB - uniforms.u_mixB.value) * damp;
    uniforms.u_pointer.value.lerp(pointerTarget, damp);
    if (!reduced) {
      uniforms.u_time.value = (now - start) * 0.001;
      points.rotation.y += 0.003;
    }
    renderer.render(scene, camera);
    rafId = window.requestAnimationFrame(loop);
  };
  rafId = window.requestAnimationFrame(loop);

  return {
    setShape(index: number) {
      targetA = index === 1 ? 1 : 0;
      targetB = index === 2 ? 1 : 0;
    },
    dispose() {
      window.cancelAnimationFrame(rafId);
      window.removeEventListener('pointermove', onMove);
      window.removeEventListener('resize', resize);
      geometry.dispose();
      material.dispose();
      renderer.dispose();
    },
  };
}
