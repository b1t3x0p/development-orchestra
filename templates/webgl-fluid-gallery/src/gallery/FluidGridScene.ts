import * as THREE from 'three';

const VERT = `
  uniform float u_velocity;
  uniform float u_hover;
  uniform vec2 u_pointer;
  varying vec2 vUv;

  void main() {
    vUv = uv;
    vec3 pos = position;
    float wave = sin(uv.y * 3.14159) * u_velocity * 0.08;
    float dist = distance(uv, u_pointer);
    float ripple = sin(dist * 12.0) * exp(-dist * 3.5) * u_hover * 0.06;
    pos.z += wave + ripple;
    gl_Position = projectionMatrix * modelViewMatrix * vec4(pos, 1.0);
  }
`;

const FRAG = `
  uniform sampler2D u_tex;
  uniform float u_velocity;
  uniform float u_hover;
  varying vec2 vUv;

  void main() {
    float shift = abs(u_velocity) * 0.008 + u_hover * 0.006;
    float r = texture2D(u_tex, vUv + vec2(shift, 0.0)).r;
    float g = texture2D(u_tex, vUv).g;
    float b = texture2D(u_tex, vUv - vec2(shift, 0.0)).b;
    gl_FragColor = vec4(r, g, b, 1.0);
  }
`;

function makeCardTexture(stops: string[], label: string): THREE.CanvasTexture {
  const cvs = document.createElement('canvas');
  cvs.width = 512;
  cvs.height = 384;
  const ctx = cvs.getContext('2d')!;
  const grad = ctx.createLinearGradient(0, 0, cvs.width, cvs.height);
  grad.addColorStop(0, stops[0] || '#f97316');
  grad.addColorStop(1, stops[1] || '#1e1b4b');
  ctx.fillStyle = grad;
  ctx.fillRect(0, 0, cvs.width, cvs.height);
  ctx.strokeStyle = 'rgba(255,255,255,0.16)';
  ctx.lineWidth = 2;
  ctx.beginPath();
  ctx.arc(340, 150, 96, 0, Math.PI * 2);
  ctx.stroke();
  ctx.fillStyle = 'rgba(255,255,255,0.22)';
  ctx.font = '600 20px system-ui';
  ctx.fillText(label, 28, 48);
  const tex = new THREE.CanvasTexture(cvs);
  tex.colorSpace = THREE.SRGBColorSpace;
  return tex;
}

export function mountFluidGallery(canvas: HTMLCanvasElement): () => void {
  const gl = canvas.getContext('webgl2') || canvas.getContext('webgl');
  if (!gl) {
    document.documentElement.classList.add('no-webgl');
    return () => {};
  }

  const renderer = new THREE.WebGLRenderer({ canvas, context: gl, antialias: true, alpha: true });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));

  const scene = new THREE.Scene();
  const camera = new THREE.OrthographicCamera(-1, 1, 1, -1, 0.1, 100);
  camera.position.z = 5;

  const geometry = new THREE.PlaneGeometry(1, 1, 24, 24);
  const cards = Array.from(document.querySelectorAll<HTMLElement>('.card')).map((el) => {
    const stops = (el.dataset.palette || '#f97316,#18181b').split(',');
    const tex = makeCardTexture(stops, el.dataset.label || 'Work');
    const uniforms = {
      u_tex: { value: tex },
      u_velocity: { value: 0 },
      u_hover: { value: 0 },
      u_pointer: { value: new THREE.Vector2(0.5, 0.5) },
    };
    const mat = new THREE.ShaderMaterial({ vertexShader: VERT, fragmentShader: FRAG, uniforms });
    const mesh = new THREE.Mesh(geometry, mat);
    scene.add(mesh);

    let hoverTarget = 0;
    const onEnter = () => { hoverTarget = 1; };
    const onLeave = () => { hoverTarget = 0; };
    const onMove = (e: PointerEvent) => {
      const rect = el.getBoundingClientRect();
      uniforms.u_pointer.value.set(
        (e.clientX - rect.left) / Math.max(1, rect.width),
        1 - (e.clientY - rect.top) / Math.max(1, rect.height)
      );
    };
    el.addEventListener('pointerenter', onEnter);
    el.addEventListener('pointerleave', onLeave);
    el.addEventListener('pointermove', onMove, { passive: true });
    return { el, mesh, mat, tex, uniforms, getHoverTarget: () => hoverTarget, cleanup: () => {
      el.removeEventListener('pointerenter', onEnter);
      el.removeEventListener('pointerleave', onLeave);
      el.removeEventListener('pointermove', onMove);
    }};
  });

  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  let lastY = window.scrollY;
  let velocity = 0;
  let rafId = 0;

  const resize = () => {
    const w = window.innerWidth;
    const h = window.innerHeight;
    renderer.setSize(w, h, false);
    camera.left = -w / 2;
    camera.right = w / 2;
    camera.top = h / 2;
    camera.bottom = -h / 2;
    camera.updateProjectionMatrix();
  };
  resize();
  window.addEventListener('resize', resize, { passive: true });

  const render = () => {
    const nextY = window.scrollY;
    const delta = nextY - lastY;
    lastY = nextY;
    velocity = reduced ? 0 : velocity * 0.88 + THREE.MathUtils.clamp(delta * 0.04, -1.5, 1.5) * 0.12;

    const w = window.innerWidth;
    const h = window.innerHeight;
    for (const c of cards) {
      const rect = c.el.getBoundingClientRect();
      c.mesh.scale.set(rect.width, rect.height, 1);
      c.mesh.position.set(rect.left - w / 2 + rect.width / 2, h / 2 - rect.top - rect.height / 2, 0);
      c.uniforms.u_velocity.value = velocity;
      c.uniforms.u_hover.value += (c.getHoverTarget() - c.uniforms.u_hover.value) * (reduced ? 1 : 0.1);
    }
    renderer.render(scene, camera);
    rafId = window.requestAnimationFrame(render);
  };
  rafId = window.requestAnimationFrame(render);

  return () => {
    window.cancelAnimationFrame(rafId);
    window.removeEventListener('resize', resize);
    geometry.dispose();
    for (const c of cards) {
      c.cleanup();
      c.mat.dispose();
      c.tex.dispose();
    }
    renderer.dispose();
  };
}
