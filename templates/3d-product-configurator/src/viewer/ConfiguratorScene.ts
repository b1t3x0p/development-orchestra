import * as THREE from 'three';
import { OrbitControls } from 'three/examples/jsm/controls/OrbitControls.js';
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js';

export type CameraPreset = 'hero' | 'top' | 'detail';

export interface ConfiguratorHandle {
  setFinish: (hex: string, metalness: number, roughness: number) => void;
  setCameraPreset: (preset: CameraPreset) => void;
  setWireframe: (enabled: boolean) => void;
  dispose: () => void;
}

const CAMERA_PRESETS: Record<CameraPreset, { pos: [number, number, number]; target: [number, number, number] }> = {
  hero: { pos: [3.2, 2.0, 4.1], target: [0, 0, 0] },
  top: { pos: [0.01, 4.8, 0.5], target: [0, 0, 0] },
  detail: { pos: [1.5, 0.7, 2.0], target: [0.2, 0.1, 0] },
};

export function createConfiguratorScene(canvas: HTMLCanvasElement): ConfiguratorHandle | null {
  const gl = canvas.getContext('webgl2') || canvas.getContext('webgl');
  if (!gl) {
    document.documentElement.classList.add('no-webgl');
    return null;
  }

  const renderer = new THREE.WebGLRenderer({ canvas, context: gl, antialias: true, powerPreference: 'high-performance' });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.05;

  const scene = new THREE.Scene();
  const pmrem = new THREE.PMREMGenerator(renderer);
  const envTexture = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;
  scene.environment = envTexture;

  const camera = new THREE.PerspectiveCamera(40, 1, 0.1, 50);
  camera.position.set(...CAMERA_PRESETS.hero.pos);

  const controls = new OrbitControls(camera, canvas);
  controls.enableDamping = true;
  controls.minDistance = 1.6;
  controls.maxDistance = 8.0;

  const bodyMaterial = new THREE.MeshPhysicalMaterial({
    color: 0x18181b,
    metalness: 0.9,
    roughness: 0.18,
    clearcoat: 0.55,
    clearcoatRoughness: 0.15,
  });

  const chassis = new THREE.Mesh(new THREE.CylinderGeometry(1.05, 1.15, 0.75, 48), bodyMaterial);
  const crown = new THREE.Mesh(new THREE.TorusGeometry(0.78, 0.14, 24, 64), bodyMaterial);
  crown.rotation.x = Math.PI / 2;
  crown.position.y = 0.42;
  scene.add(chassis, crown);

  let desiredPos = new THREE.Vector3(...CAMERA_PRESETS.hero.pos);
  let desiredTarget = new THREE.Vector3(...CAMERA_PRESETS.hero.target);
  let tweening = false;
  let rafId = 0;

  const resize = () => {
    const w = canvas.parentElement?.clientWidth || window.innerWidth;
    const h = canvas.parentElement?.clientHeight || window.innerHeight;
    renderer.setSize(w, h, false);
    camera.aspect = w / Math.max(1, h);
    camera.updateProjectionMatrix();
  };
  resize();
  window.addEventListener('resize', resize, { passive: true });
  controls.addEventListener('start', () => { tweening = false; });

  const animate = () => {
    if (tweening) {
      camera.position.lerp(desiredPos, 0.08);
      controls.target.lerp(desiredTarget, 0.08);
      if (camera.position.distanceTo(desiredPos) < 0.01) tweening = false;
    }
    controls.update();
    renderer.render(scene, camera);
    rafId = window.requestAnimationFrame(animate);
  };
  rafId = window.requestAnimationFrame(animate);

  return {
    setFinish(hex, metalness, roughness) {
      bodyMaterial.color.set(hex);
      bodyMaterial.metalness = metalness;
      bodyMaterial.roughness = roughness;
    },
    setCameraPreset(preset) {
      desiredPos.set(...CAMERA_PRESETS[preset].pos);
      desiredTarget.set(...CAMERA_PRESETS[preset].target);
      tweening = true;
    },
    setWireframe(enabled) {
      bodyMaterial.wireframe = enabled;
    },
    dispose() {
      window.cancelAnimationFrame(rafId);
      window.removeEventListener('resize', resize);
      controls.dispose();
      chassis.geometry.dispose();
      crown.geometry.dispose();
      bodyMaterial.dispose();
      envTexture.dispose();
      pmrem.dispose();
      renderer.dispose();
    },
  };
}
