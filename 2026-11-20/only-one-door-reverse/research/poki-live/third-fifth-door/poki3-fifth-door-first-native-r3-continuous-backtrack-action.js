if (state === 'start') {
  release(); capture('entry'); window.__fourthSecondStep = options.startStep || 0;
  window.__fourthSecondAscended = -1;
  window.__fourthSecondTerrain = ''; mark('gap-route-wait');
}
if (state === 'gap-route-wait') {
  release();
  const waitY = (options.landingY || [])[window.__fourthSecondStep];
  const landed = pl && waitY !== undefined && Math.abs(pl.y - waitY) <= 6 && pl.w <= 24 && pl.h <= 35;
  window.__fourthSecondLandingFrames = landed ?
    (window.__fourthSecondLandingFrames || 0) + 1 : 0;
  const waitReady = options.adaptiveLanding ?
    stateAge() >= 150 && window.__fourthSecondLandingFrames >= 4 :
    stateAge() > (options.waitMs || 600);
  if (waitReady) {
    capture('landing-' + window.__fourthSecondStep);
    const expectedY = (options.landingY || [])[window.__fourthSecondStep];
    if (expectedY !== undefined && (!pl || Math.abs(pl.y - expectedY) > 6)) {
      capture('wrong-landing-' + window.__fourthSecondStep); stop = true;
    } else if (window.__fourthSecondStep >= options.steps.length ||
        options.stopBeforeStep !== undefined && window.__fourthSecondStep >= options.stopBeforeStep) stop = true;
    else {
      window.__fourthSecondLandingFrames = 0; mark('gap-route-move');
    }
  }
}
if (state === 'gap-route-move' && pl && pl.w <= 24 && pl.h <= 35) {
  const step = options.steps[window.__fourthSecondStep];
  if (step.ascendFirst !== undefined && pl.y <= step.ascendFirst)
    window.__fourthSecondAscended = window.__fourthSecondStep;
  const directionReady = step.ascendFirst === undefined ||
    window.__fourthSecondAscended === window.__fourthSecondStep;
  send('left', directionReady && step.dir === 'left');
  send('right', directionReady && step.dir === 'right');
  send('jump', !!step.jump && stateAge() < 250);
  if ((!step.jump || stateAge() >= 66) &&
      (step.targetY === undefined || pl.y <= step.targetY) &&
      (step.dir === 'left' ? pl.x <= step.target : pl.x >= step.target)) {
    capture('target-' + window.__fourthSecondStep);
    if (step.jump && !step.nowait) {
      send('left', false); send('right', false); send('jump', true);
      mark('gap-route-brake');
    } else {
      if (!step.nowait) release();
      window.__fourthSecondStep++; mark(step.nowait ? 'gap-route-move' : 'gap-route-wait');
    }
  }
}
if (state === 'gap-route-brake') {
  send('left', false); send('right', false); send('jump', stateAge() < 200);
  if (stateAge() >= 200) {
    release(); window.__fourthSecondStep++; mark('gap-route-wait');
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
