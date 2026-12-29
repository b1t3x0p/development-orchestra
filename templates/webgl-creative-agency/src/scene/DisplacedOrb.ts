import * as THREE from 'three';

const VERT = `
  uniform float u_time;
  uniform vec2 u_pointer;
  varying float vNoise;
  varying vec3 vNormal;

  void main() {
    float n = sin(position.x * 2.6 + u_time) * cos(position.y * 2.6 - u_time * 0.8) * sin(position.z * 2.4 + u_time * 0.5);
    vNoise = n;
    vNormal = normalize(normalMatrix * normal);
    vec3 displaced = position + normal * (0.14 * n + u_pointer.x * 0.05 * position.y);
    gl_Position = projectionMatrix * modelViewMatrix * vec4(displaced, 1.0);
  }
`;

const FRAG = `
  uniform float u_accent;
  varying float vNoise;
  varying vec3 vNormal;

  void main() {
    float fresnel = pow(1.0 - max(0.0, vNormal.z), 2.2);
    vec3 c1 = vec3(0.98, 0.44, 0.52);
    vec3 c2 = vec3(0.49, 0.23, 0.93);
    vec3 c3 = vec3(0.22, 0.74, 0.97);
    vec3 tint = mix(c1, mix(c2, c3, u_accent), 0.5 + 0.5 * vNoise);
    vec3 finalCol = mix(tint * 0.35, tint, fresnel + 0.35);
    gl_FragColor = vec4(finalCol, 1.0);
  }
`;

export interface OrbHandle {
  setAccent: (accent: number) => void;
  dispose: () => void;
}

export function mountCreativeOrb(canvas: HTMLCanvasElement): OrbHandle | null {
  const gl = canvas.getContext('webgl2') || canvas.getContext('webgl');
  if (!gl) {
    document.documentElement.classList.add('no-webgl');
    return null;
  }

  const renderer = new THREE.WebGLRenderer({ canvas, context: gl, antialias: true, alpha: true });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));

  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(42, 1, 0.1, 30);
  camera.position.z = 4.1;

  const geometry = new THREE.IcosahedronGeometry(1.35, 32);
  const uniforms = {
    u_time: { value: 0 },
    u_accent: { value: 0.15 },
    u_pointer: { value: new THREE.Vector2(0, 0) },
  };
  const material = new THREE.ShaderMaterial({ vertexShader: VERT, fragmentShader: FRAG, uniforms });
  const mesh = new THREE.Mesh(geometry, material);
  scene.add(mesh);

  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  let accentTarget = 0.15;
  const ptrTarget = new THREE.Vector2(0, 0);
  let rafId = 0;

  const onMove = (e: PointerEvent) => {
    ptrTarget.set(
      (e.clientX / Math.max(1, window.innerWidth)) * 2 - 1,
      -(e.clientY / Math.max(1, window.innerHeight)) * 2 + 1
    );
  };
  window.addEventListener('pointermove', onMove, { passive: true });

  const resize = () => {
    const parent = canvas.parentElement;
    const w = parent?.clientWidth || 420;
    const h = parent?.clientHeight || 420;
    renderer.setSize(w, h, false);
    camera.aspect = w / Math.max(1, h);
    camera.updateProjectionMatrix();
  };
  resize();
  window.addEventListener('resize', resize, { passive: true });

  const start = performance.now();
  const render = (now: number) => {
    const damp = reduced ? 1 : 0.08;
    uniforms.u_accent.value += (accentTarget - uniforms.u_accent.value) * damp;
    uniforms.u_pointer.value.lerp(ptrTarget, damp);
    if (!reduced) {
      uniforms.u_time.value = (now - start) * 0.0014;
      mesh.rotation.y += 0.004;
    }
    renderer.render(scene, camera);
    rafId = window.requestAnimationFrame(render);
  };
  rafId = window.requestAnimationFrame(render);

  return {
    setAccent(accent) {
      accentTarget = THREE.MathUtils.clamp(accent, 0, 1);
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
