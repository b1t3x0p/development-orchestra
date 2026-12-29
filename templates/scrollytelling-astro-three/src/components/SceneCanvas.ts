import * as THREE from 'three';

export interface SceneHandle {
  setProgress: (value: number) => void;
  dispose: () => void;
}

/** Mounts a responsive Three.js PBR stage driven by normalized scroll progress [0..1]. */
export function mountScrollyScene(canvas: HTMLCanvasElement): SceneHandle | null {
  const probe = canvas.getContext('webgl2') || canvas.getContext('webgl');
  if (!probe) {
    document.documentElement.classList.add('no-webgl');
    return null;
  }

  const renderer = new THREE.WebGLRenderer({ canvas, context: probe, antialias: true, alpha: true, powerPreference: 'high-performance' });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.1;

  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(42, 1, 0.1, 60);
  camera.position.set(0, 0.6, 5.2);

  const keyLight = new THREE.DirectionalLight(0xffeedd, 2.8);
  keyLight.position.set(3.5, 4.5, 4);
  const rimLight = new THREE.DirectionalLight(0xf97316, 2.2);
  rimLight.position.set(-4, -1.5, -3);
  const ambient = new THREE.HemisphereLight(0xd4d4d8, 0x18181b, 0.9);
  scene.add(keyLight, rimLight, ambient);

  const heroGroup = new THREE.Group();
  const coreMesh = new THREE.Mesh(
    new THREE.TorusKnotGeometry(1.05, 0.34, 180, 32),
    new THREE.MeshStandardMaterial({ color: 0x27272a, metalness: 0.88, roughness: 0.22 })
  );
  const ringMesh = new THREE.Mesh(
    new THREE.TorusGeometry(1.85, 0.035, 24, 96),
    new THREE.MeshStandardMaterial({ color: 0xf97316, emissive: 0xf97316, emissiveIntensity: 0.45, metalness: 0.4, roughness: 0.3 })
  );
  ringMesh.rotation.x = Math.PI * 0.35;
  heroGroup.add(coreMesh, ringMesh);
  scene.add(heroGroup);

  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  let targetProgress = 0;
  let currentProgress = 0;
  let rafId = 0;

  const onResize = () => {
    const parent = canvas.parentElement;
    const width = parent?.clientWidth || window.innerWidth;
    const height = parent?.clientHeight || window.innerHeight;
    renderer.setSize(width, height, false);
    camera.aspect = width / Math.max(1, height);
    camera.updateProjectionMatrix();
  };
  onResize();
  window.addEventListener('resize', onResize, { passive: true });

  const renderLoop = () => {
    const damp = reducedMotion ? 1 : 0.08;
    currentProgress += (targetProgress - currentProgress) * damp;
    heroGroup.rotation.y = currentProgress * Math.PI * 2.2;
    heroGroup.rotation.x = Math.sin(currentProgress * Math.PI) * 0.45;
    ringMesh.rotation.z = -currentProgress * Math.PI * 1.4;
    camera.position.z = 5.2 - currentProgress * 1.35;
    camera.lookAt(0, 0, 0);
    renderer.render(scene, camera);
    rafId = window.requestAnimationFrame(renderLoop);
  };
  rafId = window.requestAnimationFrame(renderLoop);

  return {
    setProgress(value: number) {
      targetProgress = Math.min(1, Math.max(0, value));
    },
    dispose() {
      window.cancelAnimationFrame(rafId);
      window.removeEventListener('resize', onResize);
      coreMesh.geometry.dispose();
      (coreMesh.material as THREE.Material).dispose();
      ringMesh.geometry.dispose();
      (ringMesh.material as THREE.Material).dispose();
      renderer.dispose();
    },
  };
}
