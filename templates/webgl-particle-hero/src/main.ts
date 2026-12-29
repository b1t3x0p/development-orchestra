import './style.css';
import { mountParticleHero } from './particles/ParticleField';

const canvas = document.getElementById('particle-canvas') as HTMLCanvasElement | null;
if (canvas) {
  const stage = mountParticleHero(canvas);
  document.querySelectorAll<HTMLButtonElement>('.tab').forEach((btn) => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('.tab').forEach((el) => el.classList.remove('active'));
      btn.classList.add('active');
      stage?.setShape(Number(btn.dataset.shape ?? 0));
    });
  });
  window.addEventListener('beforeunload', () => stage?.dispose());
}
