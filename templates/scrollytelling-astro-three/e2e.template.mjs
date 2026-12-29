import assert from 'node:assert/strict';

/** Scrolls directly to a fraction (0..1) inside a pinned .sticky-track without click-scroll reset. */
export async function scrollToTrackFraction(page, id, fraction) {
  await page.evaluate(({ elId, frac }) => {
    const el = document.getElementById(elId);
    if (!el) throw new Error(`Missing section #${elId}`);
    const maxY = Math.max(0, el.offsetHeight - window.innerHeight);
    window.scrollTo({ top: el.offsetTop + Math.round(maxY * frac), behavior: 'instant' });
  }, { elId: id, frac: fraction });
  await page.waitForTimeout(300);
}

/** Verifies horizontal overflow <= 1px across standard viewports and checks WebGL disabled fallback. */
export async function verifyResponsiveAndFallback(browser, baseUrl, extraChecks) {
  const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 } });
  const page = await ctx.newPage();
  const errors = [];
  page.on('console', (m) => { if (m.type() === 'error') errors.push(m.text()); });
  page.on('pageerror', (e) => errors.push(e.message));
  await page.goto(baseUrl, { waitUntil: 'networkidle' });
  if (extraChecks) await extraChecks(page);

  for (const vp of [
    { width: 1440, height: 900 },
    { width: 1280, height: 720 },
    { width: 768, height: 1024 },
    { width: 390, height: 844 },
    { width: 320, height: 568 },
  ]) {
    await page.setViewportSize(vp);
    await page.evaluate(() => window.scrollTo(0, 0));
    await page.waitForTimeout(150);
    const overflow = await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
    assert.ok(overflow <= 1, `Horizontal overflow at ${vp.width}x${vp.height}: ${overflow}px`);
  }
  assert.equal(errors.length, 0, `Runtime errors: ${errors.join('; ')}`);

  const fbCtx = await browser.newContext({ viewport: { width: 1280, height: 720 }, reducedMotion: 'reduce' });
  const fbPage = await fbCtx.newPage();
  await fbPage.addInitScript(() => {
    const orig = HTMLCanvasElement.prototype.getContext;
    HTMLCanvasElement.prototype.getContext = function (type, ...rest) {
      if (typeof type === 'string' && type.includes('webgl')) return null;
      return orig.call(this, type, ...rest);
    };
  });
  await fbPage.goto(baseUrl, { waitUntil: 'networkidle' });
  await fbPage.waitForFunction(() => document.documentElement.classList.contains('no-webgl'));
  await ctx.close();
  await fbCtx.close();
}
