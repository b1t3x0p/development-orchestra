import './style.css';
import { ShaderBackdropElement } from './ShaderBackdrop';

ShaderBackdropElement.register();

const toggleBtn = document.getElementById('toggle-motion') as HTMLButtonElement | null;
const backdrop = document.querySelector('shader-backdrop') as ShaderBackdropElement | null;
let paused = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

if (toggleBtn && backdrop) {
  toggleBtn.textContent = paused ? 'Resume Shader' : 'Pause Shader';
  toggleBtn.addEventListener('click', () => {
    paused = !paused;
    backdrop.setPaused(paused);
    toggleBtn.textContent = paused ? 'Resume Shader' : 'Pause Shader';
  });
}
