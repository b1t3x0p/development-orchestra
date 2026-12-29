import './style.css';
import { mountBentoGlobe } from './globe/GlobeStage';

const canvas = document.getElementById('globe-canvas') as HTMLCanvasElement | null;
if (canvas) {
  const globe = mountBentoGlobe(canvas);
  document.querySelectorAll<HTMLButtonElement>('.region-btn').forEach((btn) => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('.region-btn').forEach((el) => el.classList.remove('active'));
      btn.classList.add('active');
      globe?.focusCoordinates(Number(btn.dataset.lat ?? 0), Number(btn.dataset.lon ?? 0));
    });
  });
  window.addEventListener('beforeunload', () => globe?.dispose());
}
