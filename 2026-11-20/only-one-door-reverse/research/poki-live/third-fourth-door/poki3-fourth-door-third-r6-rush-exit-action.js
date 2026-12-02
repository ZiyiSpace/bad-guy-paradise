if (state === 'start') {
  release(); capture('entry'); window.__thirdPhase = 0;
  window.__thirdLandFrames = 0; window.__thirdGap = 0;
  mark('gap-pit-walk');
}
const actor = pl && pl.w <= 30 && pl.h <= 36;
const toothRow = rowMasks.find(r => r.y === 285);
const fields = toothRow ? toothRow.ranges.filter(r => r[1] - r[0] >= 30 && r[0] < 870) : [];
if (state === 'gap-pit-walk' && actor) {
  send('right', pl.x < 548);
  if (pl.x >= 548 && pl.y >= 324) {
    release(); capture('pit-bottom'); mark('gap-pit-land');
  }
}
if (state === 'gap-pit-land') {
  release();
  const expected = [330,294,258][window.__thirdPhase];
  window.__thirdLandFrames = actor && Math.abs(pl.y - expected) <= 6 ?
    window.__thirdLandFrames + 1 : 0;
  if (stateAge() >= 150 && window.__thirdLandFrames >= 4) {
    capture('pit-landing-' + window.__thirdPhase);
    if (window.__thirdPhase < 2) {
      window.__thirdLandFrames = 0; mark('gap-pit-jump');
    } else mark('gap-spike-wait');
  }
}
if (state === 'gap-pit-jump') {
  send('jump', stateAge() < 300);
  if (stateAge() >= 350) {
    release(); window.__thirdPhase++; window.__thirdLandFrames = 0;
    mark('gap-pit-land');
  }
}
if (state === 'gap-spike-wait' && actor) {
  release();
  const incoming = fields.find(r => r[0] > pl.x - 36 &&
    r[0] <= pl.x + (options.spikeLead || 18));
  if (incoming) {
    capture('spike-takeoff-' + window.__thirdGap);
    window.__thirdCrossed = false; mark('gap-spike-jump');
  }
}
if (state === 'gap-spike-jump' && actor) {
  send('jump', stateAge() < 300);
  if (fields.some(r => r[1] <= pl.x && r[1] > pl.x - 45))
    window.__thirdCrossed = true;
  if (window.__thirdCrossed && stateAge() >= 400 && Math.abs(pl.y - 258) <= 6) {
    release(); capture('spike-cleared-' + window.__thirdGap);
    window.__thirdGap++; mark('gap-safe-walk');
  }
}
if (state === 'gap-safe-walk' && actor) {
  const target = (options.gapTargets || [660,804,906])[window.__thirdGap - 1];
  send('right', pl.x < target);
  if (pl.x >= target) {
    release(); capture('safe-gap-' + window.__thirdGap);
    mark(window.__thirdGap >= (options.gapTargets || [660,804,906]).length ?
      'gap-door-settle' : 'gap-spike-wait');
  }
}
if (state === 'gap-door-settle' && stateAge() > 1000) {
  release(); capture('door-settled'); stop = true;
}
if ((!actor) && stateAge() > 500 && state !== 'gap-absent') {
  release(); capture('absent'); mark('gap-absent');
}
if (state === 'gap-absent' && stateAge() > 1000) {
  release(); capture('absent-settled'); stop = true;
}
