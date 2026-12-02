let headCX = null;
if (pl && pl.w <= 24 && pl.h >= 18 && pl.h <= 35) {
  let headLeft = 320, headRight = -1;
  for (let x = Math.floor(pl.x / 3); x < Math.ceil((pl.x + pl.w) / 3); x++) {
    const n = (Math.floor(pl.y / 3) * 320 + x) * 4;
    if (d[n] < 25 && d[n + 1] < 25 && d[n + 2] < 25) {
      headLeft = Math.min(headLeft, x); headRight = Math.max(headRight, x);
    }
  }
  if (headRight >= headLeft) headCX = (headLeft + headRight + 1) * 1.5;
}
records[records.length - 1].headCX = headCX;
if (state === 'start') {
  release(); window.__fourthDoorTerrain = '';
  window.__fourthDoorJumpIndex = 0;
  window.__fourthBumpApproached = false;
  window.__fourthPostWalked = false;
  capture('entry'); mark(options.routeMode === 'finish' ? 'gap-walk-post-bump' :
    options.routeMode === 'bump' ? 'gap-bump-approach' :
    ['reversed', 'full'].includes(options.routeMode) ? 'gap-run-first-spikes' :
    options.walkEdge ? 'gap-walk-edge' : 'gap-first-jump');
}
if (state === 'gap-walk-post-bump' && pl && pl.w <= 24 && pl.h <= 35) {
  send('left', false); send('right', true); send('jump', false);
  if (pl.x >= 534) {
    release(); window.__fourthPostWalked = true;
    capture('pre-stair-spikes'); mark('gap-route-wait');
  }
}
if (state === 'gap-bump-approach' && pl && pl.w <= 24 && pl.h <= 35) {
  send('left', false); send('right', true); send('jump', false);
  if (pl.x >= 390) {
    release(); window.__fourthBumpApproached = true; capture('bump-approach');
    mark(options.routeMode === 'full' ? 'gap-route-wait' : 'gap-wait');
  }
}
if (state === 'gap-run-first-spikes' && pl && pl.w <= 24 && pl.h <= 35) {
  send('left', false); send('right', true); send('jump', false);
  if (pl.x >= 138) {
    release(); capture('first-safe-spikes'); mark('gap-route-wait');
  }
}
if (state === 'gap-route-wait') {
  release();
  if (stateAge() > 700) {
    capture('safe-landing-' + window.__fourthDoorJumpIndex);
    if (window.__fourthDoorJumpIndex >= (options.jumpTargets || []).length) stop = true;
    else if (options.routeMode === 'full' && window.__fourthDoorJumpIndex === 3 &&
        !window.__fourthBumpApproached) mark('gap-bump-approach');
    else if (options.routeMode === 'full' && window.__fourthDoorJumpIndex === 4 &&
        !window.__fourthPostWalked) mark('gap-walk-post-bump');
    else mark('gap-route-jump');
  }
}
if (state === 'gap-route-jump' && pl && pl.w <= 24 && pl.h <= 35) {
  send('left', false); send('right', true); send('jump', stateAge() < 250);
  if (pl.x >= options.jumpTargets[window.__fourthDoorJumpIndex]) {
    release(); window.__fourthDoorJumpIndex++;
    capture('jump-target-' + window.__fourthDoorJumpIndex); mark('gap-route-wait');
  }
}
if (state === 'gap-walk-edge' && pl && pl.w <= 24 && pl.h <= 35) {
  send('left', false); send('right', true); send('jump', false);
  if (pl.x >= 84) { capture('jump-takeoff'); mark('gap-first-jump'); }
}
if (state === 'gap-first-jump' && pl && pl.w <= 24 && pl.h <= 35) {
  send('left', false);
  send('right', options.routeMode !== 'jump-only');
  const jumpDown = options.routeMode === 'walk' ? false : options.routeMode === 'double-jump' ?
    (stateAge() < 230 || stateAge() >= 330 && stateAge() < 650) :
    options.heldLanding || options.routeMode === 'held-jump' || stateAge() < 250;
  send('jump', jumpDown);
  if (options.routeMode === 'jump-only' ? stateAge() > 500 :
      (options.headTarget ? headCX >= options.headTarget :
        pl.x >= (options.routeMode === 'held-jump' ? 870 : options.firstTarget || 186))) {
    release(); send('jump', !!options.heldLanding);
    capture('first-jump-result'); mark('gap-wait');
  }
}
if (state === 'gap-wait') {
  send('left', false); send('right', false); send('jump', !!options.heldLanding);
  if (stateAge() > 1000) { release(); capture('settled'); stop = true; }
}
const signature = JSON.stringify(rowMasks.filter(r => r.y >= 144));
if (signature !== window.__fourthDoorTerrain) {
  window.__fourthDoorTerrain = signature; capture('terrain-changed');
}
if ((!pl || pl.w > 24 || pl.h > 35) && stateAge() > 500 && state !== 'gap-absent') {
  release(); capture('absent'); mark('gap-absent');
}
if (state === 'gap-absent' && stateAge() > 1000) {
  release(); capture('absent-settled'); stop = true;
}
