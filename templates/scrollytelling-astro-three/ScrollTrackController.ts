export function computeTrackProgress(el: HTMLElement | null): number {
  if (!el) return 0;
  const rect = el.getBoundingClientRect();
  const scrollable = Math.max(1, rect.height - window.innerHeight);
  if (rect.top > 0) return 0;
  return Math.min(1, Math.max(0, -rect.top / scrollable));
}

export function applyTriplanarCylinderUVs(
  posAttr: { count: number; getX(i: number): number; getY(i: number): number; getZ(i: number): number },
  normAttr: { getY(i: number): number },
  uvAttr: { setXY(i: number, u: number, v: number): void; needsUpdate: boolean }
): void {
  for (let i = 0; i < posAttr.count; i++) {
    const x = posAttr.getX(i);
    const y = posAttr.getY(i);
    const z = posAttr.getZ(i);
    if (Math.abs(normAttr.getY(i)) < 0.55) {
      const theta = Math.atan2(z, x) / (Math.PI * 2) + 0.5;
      uvAttr.setXY(i, theta * 3.2, y * 1.65 + 0.25);
    } else {
      uvAttr.setXY(i, x * 0.55 + 0.5, z * 0.55 + 0.5);
    }
  }
  uvAttr.needsUpdate = true;
}
