import './style.css';
import { createConfiguratorScene, type CameraPreset } from './viewer/ConfiguratorScene';

const canvas = document.getElementById('configurator-canvas') as HTMLCanvasElement | null;
if (canvas) {
  const viewer = createConfiguratorScene(canvas);

  document.querySelectorAll<HTMLButtonElement>('.swatch').forEach((btn) => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('.swatch').forEach((el) => el.classList.remove('active'));
      btn.classList.add('active');
      viewer?.setFinish(
        btn.dataset.color || '#18181b',
        Number(btn.dataset.metal ?? 0.9),
        Number(btn.dataset.rough ?? 0.2)
      );
    });
  });

  document.querySelectorAll<HTMLButtonElement>('.view-btn').forEach((btn) => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('.view-btn').forEach((el) => el.classList.remove('active'));
      btn.classList.add('active');
      viewer?.setCameraPreset((btn.dataset.view as CameraPreset) || 'hero');
    });
  });

  const wireToggle = document.getElementById('wireframe-toggle') as HTMLInputElement | null;
  wireToggle?.addEventListener('change', () => {
    viewer?.setWireframe(wireToggle.checked);
  });

  window.addEventListener('beforeunload', () => viewer?.dispose());
}
