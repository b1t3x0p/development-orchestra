import * as THREE from 'three';

export interface GlobeHandle {
  focusCoordinates: (latDeg: number, lonDeg: number) => void;
  dispose: () => void;
}

function latLonToVec3(latDeg: number, lonDeg: number, radius: number): THREE.Vector3 {
  const phi = THREE.MathUtils.degToRad(90 - latDeg);
  const theta = THREE.MathUtils.degToRad(lonDeg + 180);
  return new THREE.Vector3(
    -radius * Math.sin(phi) * Math.cos(theta),
    radius * Math.cos(phi),
    radius * Math.sin(phi) * Math.sin(theta)
  );
}

export function mountBentoGlobe(canvas: HTMLCanvasElement): GlobeHandle | null {
  const gl = canvas.getContext('webgl2') || canvas.getContext('webgl');
  if (!gl) {
    document.documentElement.classList.add('no-webgl');
    return null;
  }

  const renderer = new THREE.WebGLRenderer({ canvas, context: gl, antialias: true, alpha: true });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));

  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(40, 1, 0.1, 40);
  camera.position.set(0, 0.25, 4.4);

  const globeGroup = new THREE.Group();
  const sphereGeo = new THREE.IcosahedronGeometry(1.35, 5);
  const sphereMat = new THREE.MeshBasicMaterial({ color: 0x1e293b, wireframe: true, transparent: true, opacity: 0.48 });
  const coreMesh = new THREE.Mesh(sphereGeo, sphereMat);

  const innerGeo = new THREE.SphereGeometry(1.3, 32, 32);
  const innerMat = new THREE.MeshBasicMaterial({ color: 0x090d16 });
  const innerMesh = new THREE.Mesh(innerGeo, innerMat);

  const ringGeo = new THREE.TorusGeometry(1.62, 0.012, 12, 96);
  const ringMat = new THREE.MeshBasicMaterial({ color: 0x38bdf8, transparent: true, opacity: 0.65 });
  const ringMesh = new THREE.Mesh(ringGeo, ringMat);
  ringMesh.rotation.x = Math.PI * 0.4;

  const nodes = [
    [37.7, -122.4],
    [50.1, 8.6],
    [35.6, 139.7],
    [-33.8, 151.2],
  ] as const;

  const pinGeo = new THREE.SphereGeometry(0.045, 12, 12);
  const pinMat = new THREE.MeshBasicMaterial({ color: 0xf97316 });
  const pinMeshes = nodes.map(([lat, lon]) => {
    const m = new THREE.Mesh(pinGeo, pinMat);
    m.position.copy(latLonToVec3(lat, lon, 1.37));
    globeGroup.add(m);
    return m;
  });

  globeGroup.add(innerMesh, coreMesh, ringMesh);
  scene.add(globeGroup);

  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  let targetRotY = 0;
  let targetRotX = 0.25;
  let autoSpin = !reduced;
  let rafId = 0;

  const resize = () => {
    const parent = canvas.parentElement;
    const w = parent?.clientWidth || 640;
    const h = parent?.clientHeight || 400;
    renderer.setSize(w, h, false);
    camera.aspect = w / Math.max(1, h);
    camera.updateProjectionMatrix();
  };
  resize();
  window.addEventListener('resize', resize, { passive: true });

  const render = () => {
    if (autoSpin) targetRotY += 0.0025;
    globeGroup.rotation.y += (targetRotY - globeGroup.rotation.y) * (reduced ? 1 : 0.08);
    globeGroup.rotation.x += (targetRotX - globeGroup.rotation.x) * (reduced ? 1 : 0.08);
    ringMesh.rotation.z += reduced ? 0 : 0.002;
    renderer.render(scene, camera);
    rafId = window.requestAnimationFrame(render);
  };
  rafId = window.requestAnimationFrame(render);

  return {
    focusCoordinates(latDeg, lonDeg) {
      autoSpin = false;
      targetRotY = THREE.MathUtils.degToRad(-lonDeg - 90);
      targetRotX = THREE.MathUtils.degToRad(latDeg * 0.5);
    },
    dispose() {
      window.cancelAnimationFrame(rafId);
      window.removeEventListener('resize', resize);
      for (const p of pinMeshes) p.removeFromParent();
      pinGeo.dispose();
      pinMat.dispose();
      sphereGeo.dispose();
      sphereMat.dispose();
      innerGeo.dispose();
      innerMat.dispose();
      ringGeo.dispose();
      ringMat.dispose();
      renderer.dispose();
    },
  };
}
