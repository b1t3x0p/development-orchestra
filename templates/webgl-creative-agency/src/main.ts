import './style.css';
import { mountCreativeOrb } from './scene/DisplacedOrb';

const canvas = document.getElementById('agency-orb') as HTMLCanvasElement | null;
if (canvas) {
  const orb = mountCreativeOrb(canvas);
  document.querySelectorAll<HTMLButtonElement>('.work-row').forEach((row) => {
    const activate = () => {
      document.querySelectorAll('.work-row').forEach((el) => el.classList.remove('active'));
      row.classList.add('active');
      orb?.setAccent(Number(row.dataset.accent ?? 0.15));
    };
    row.addEventListener('pointerenter', activate);
    row.addEventListener('click', activate);
  });
  window.addEventListener('beforeunload', () => orb?.dispose());
}
