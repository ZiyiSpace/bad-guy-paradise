if (state === 'start') window.__fifthFirstColumnsSeen = false;
const columnRow = rowMasks.find(r => r.y === 252);
const rightColumnVisible = columnRow && columnRow.ranges.some(r => r[0] >= 462 && r[0] < 650);
if (rightColumnVisible) window.__fifthFirstColumnsSeen = true;
if (state === 'gap-route-wait' && window.__fourthSecondStep >= options.steps.length) {
  release(); capture('last-left-landing'); mark('gap-column-watch');
}
if (window.__fifthFirstColumnsSeen && !rightColumnVisible &&
    (state === 'gap-column-watch' || !state.startsWith('gap-column-')) &&
    pl && pl.w <= 24 && pl.h >= 18 && pl.h <= 35) {
  release(); capture('right-column-gone'); mark('gap-column-wait');
}
if (state === 'gap-column-wait') {
  release();
  const floor = rowMasks.find(r => r.y === 360);
  const right = floor && floor.ranges.find(r => r[0] >= 462);
  if (right && right[0] <= 498 && pl && pl.y <= 336) {
    capture('gap-restored'); mark(pl.x >= 498 ? 'gap-column-exit' : 'gap-column-hop');
  }
}
if (state === 'gap-column-hop') {
  send('right',true); send('jump',stateAge() < 250);
  if (pl && pl.x >= 504) {
    send('jump',false); mark('gap-column-exit');
  }
}
if (state === 'gap-column-exit') {
  send('right',true); send('jump',false);
  if ((!pl || pl.w > 24 || pl.h > 35) && stateAge() > 500) {
    release(); capture('exit-absent'); mark('gap-column-settle');
  }
}
if (state === 'gap-column-settle' && stateAge() > 1000) {
  release(); capture('exit-settled'); stop = true;
}

  if(!state.startsWith('gap-column-')){if (state === 'start') {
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
}