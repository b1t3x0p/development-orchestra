import './style.css';
import { mountFluidGallery } from './gallery/FluidGridScene';

const canvas = document.getElementById('gallery-canvas') as HTMLCanvasElement | null;
if (canvas) {
  const dispose = mountFluidGallery(canvas);
  window.addEventListener('beforeunload', dispose);
}
