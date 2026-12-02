if (state === 'start') {
  release(); capture('entry'); window.__fourthSecondStep = options.startStep || 0;
  window.__fourthSecondTerrain = ''; mark('gap-route-wait');
}
if (state === 'gap-route-wait') {
  release();
  if (stateAge() > (options.waitMs || 600)) {
    capture('landing-' + window.__fourthSecondStep);
    const expectedY = (options.landingY || [])[window.__fourthSecondStep];
    if (expectedY !== undefined && (!pl || Math.abs(pl.y - expectedY) > 6)) {
      capture('wrong-landing-' + window.__fourthSecondStep); stop = true;
    } else if (window.__fourthSecondStep >= options.steps.length) stop = true;
    else mark('gap-route-move');
  }
}
if (state === 'gap-route-move' && pl && pl.w <= 24 && pl.h <= 35) {
  const step = options.steps[window.__fourthSecondStep];
  send('left', step.dir === 'left'); send('right', step.dir === 'right');
  send('jump', !!step.jump && stateAge() < 250);
  if ((!step.jump || stateAge() >= 66) &&
      (step.dir === 'left' ? pl.x <= step.target : pl.x >= step.target)) {
    if (!step.nowait) release();
    capture('target-' + window.__fourthSecondStep);
    window.__fourthSecondStep++; mark(step.nowait ? 'gap-route-move' : 'gap-route-wait');
  }
}
const terrainSignature = JSON.stringify(rowMasks.filter(r => r.y >= 144));
if (terrainSignature !== window.__fourthSecondTerrain) {
  window.__fourthSecondTerrain = terrainSignature; capture('terrain-changed');
}
if ((!pl || pl.w > 24 || pl.h > 35) && stateAge() > 500 && state !== 'gap-absent') {
  release(); capture('absent'); mark('gap-absent');
}
if (state === 'gap-absent' && stateAge() > 1000) {
  release(); capture('absent-settled'); stop = true;
}
