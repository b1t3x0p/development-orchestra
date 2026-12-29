/**
 * Zero-dependency <shader-backdrop> Custom Element.
 * Pattern adapted cleanly from learosema/webgl-templates (MIT).
 */
export class ShaderBackdropElement extends HTMLElement {
  private canvas: HTMLCanvasElement | null = null;
  private gl: WebGLRenderingContext | null = null;
  private program: WebGLProgram | null = null;
  private positionBuffer: WebGLBuffer | null = null;
  private ro: ResizeObserver | null = null;
  private rafId = 0;
  private paused = false;
  private startMs = performance.now();
  private pointer: [number, number] = [0.5, 0.5];

  private uTime: WebGLUniformLocation | null = null;
  private uRes: WebGLUniformLocation | null = null;
  private uPtr: WebGLUniformLocation | null = null;

  static register(): void {
    if (!customElements.get('shader-backdrop')) {
      customElements.define('shader-backdrop', ShaderBackdropElement);
    }
  }

  connectedCallback(): void {
    if (!this.gl) this.setup();
  }

  disconnectedCallback(): void {
    this.dispose();
  }

  setPaused(next: boolean): void {
    this.paused = next;
    if (!next && this.gl && !this.rafId) {
      this.rafId = window.requestAnimationFrame(this.renderFrame);
    }
  }

  private compile(gl: WebGLRenderingContext, type: number, source: string): WebGLShader {
    const shader = gl.createShader(type);
    if (!shader) throw new Error('Failed to allocate WebGL shader');
    gl.shaderSource(shader, source.trim());
    gl.compileShader(shader);
    if (!gl.getShaderParameter(shader, gl.COMPILE_STATUS)) {
      const log = gl.getShaderInfoLog(shader) || 'Shader compile failure';
      gl.deleteShader(shader);
      throw new Error(log);
    }
    return shader;
  }

  private setup(): void {
    const vertEl = this.querySelector('script[type="x-shader/x-vertex"]');
    const fragEl = this.querySelector('script[type="x-shader/x-fragment"]');
    if (!vertEl?.textContent || !fragEl?.textContent) return;

    const canvas = document.createElement('canvas');
    canvas.style.cssText = 'display:block;width:100%;height:100%;';
    const gl = canvas.getContext('webgl', { alpha: false, antialias: false });
    if (!gl) {
      document.documentElement.classList.add('no-webgl');
      return;
    }

    this.canvas = canvas;
    this.gl = gl;
    this.appendChild(canvas);

    const vs = this.compile(gl, gl.VERTEX_SHADER, vertEl.textContent);
    const fs = this.compile(gl, gl.FRAGMENT_SHADER, fragEl.textContent);
    const program = gl.createProgram();
    if (!program) return;
    gl.attachShader(program, vs);
    gl.attachShader(program, fs);
    gl.linkProgram(program);
    gl.deleteShader(vs);
    gl.deleteShader(fs);
    if (!gl.getProgramParameter(program, gl.LINK_STATUS)) {
      document.documentElement.classList.add('no-webgl');
      return;
    }

    gl.useProgram(program);
    this.program = program;

    const buffer = gl.createBuffer();
    gl.bindBuffer(gl.ARRAY_BUFFER, buffer);
    // Single oversized clip-space triangle avoids diagonal quad seam artifacts.
    gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
    const posLoc = gl.getAttribLocation(program, 'a_position');
    gl.enableVertexAttribArray(posLoc);
    gl.vertexAttribPointer(posLoc, 2, gl.FLOAT, false, 0, 0);
    this.positionBuffer = buffer;

    this.uTime = gl.getUniformLocation(program, 'u_time');
    this.uRes = gl.getUniformLocation(program, 'u_resolution');
    this.uPtr = gl.getUniformLocation(program, 'u_pointer');

    window.addEventListener('pointermove', this.onPointerMove, { passive: true });
    this.ro = new ResizeObserver(() => this.resize());
    this.ro.observe(this);
    this.resize();

    const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    this.drawOnce(0.25);
    if (!reducedMotion) {
      this.rafId = window.requestAnimationFrame(this.renderFrame);
    }
  }

  private onPointerMove = (e: PointerEvent): void => {
    this.pointer = [e.clientX / Math.max(1, window.innerWidth), 1 - e.clientY / Math.max(1, window.innerHeight)];
  };

  private resize(): void {
    if (!this.canvas || !this.gl) return;
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    const w = Math.max(1, Math.floor(this.clientWidth * dpr));
    const h = Math.max(1, Math.floor(this.clientHeight * dpr));
    this.canvas.width = w;
    this.canvas.height = h;
    this.gl.viewport(0, 0, w, h);
    if (this.uRes) this.gl.uniform2f(this.uRes, w, h);
  }

  private drawOnce(elapsedSec: number): void {
    if (!this.gl) return;
    if (this.uTime) this.gl.uniform1f(this.uTime, elapsedSec);
    if (this.uPtr) this.gl.uniform2f(this.uPtr, this.pointer[0], this.pointer[1]);
    this.gl.drawArrays(this.gl.TRIANGLES, 0, 3);
  }

  private renderFrame = (now: number): void => {
    if (this.paused) {
      this.rafId = 0;
      return;
    }
    this.drawOnce((now - this.startMs) * 0.001);
    this.rafId = window.requestAnimationFrame(this.renderFrame);
  };

  dispose(): void {
    if (this.rafId) window.cancelAnimationFrame(this.rafId);
    window.removeEventListener('pointermove', this.onPointerMove);
    this.ro?.disconnect();
    if (this.gl) {
      if (this.positionBuffer) this.gl.deleteBuffer(this.positionBuffer);
      if (this.program) this.gl.deleteProgram(this.program);
    }
    this.canvas?.remove();
    this.gl = null;
  }
}
