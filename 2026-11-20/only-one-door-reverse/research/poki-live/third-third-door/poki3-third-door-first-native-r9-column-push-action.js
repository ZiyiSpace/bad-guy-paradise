if (state === 'start') {
  release(); window.__thirdDoorTerrain = ''; window.__thirdSawNear = false;
  window.__thirdWaitDone = false;
  capture('entry'); mark(['lower', 'hole'].includes(options.routeMode) ? 'gap-upper-return' : 'gap-forward');
}
const signature = JSON.stringify(rowMasks.filter(r => r.y >= 72));
if (signature !== window.__thirdDoorTerrain) {
  window.__thirdDoorTerrain = signature; capture('terrain-changed');
}
if (state === 'gap-forward' && pl && pl.w <= 45 && pl.h <= 45) {
  send('right', true); send('left', false); send('jump', false);
  if (['wait', 'full', 'push'].includes(options.routeMode) && !window.__thirdWaitDone && pl.x >= 315) {
    release(); capture('wait-before-saws'); mark('gap-saw-wait');
  }
  if (['wait', 'full', 'push'].includes(options.routeMode) && window.__thirdWaitDone && pl.x >= 606) {
    release(); capture('wait-over-opening'); mark('gap-hole-wait');
  }
  if (pl.y >= 300 && options.stage === 1) {
    send('right', false); send('left', true); capture('lower-return'); mark('gap-return');
  }
  if (pl.y > 420) { release(); capture('dropped'); mark('gap-fall-watch'); }
}
if (state === 'gap-saw-wait') {
  release();
  const saws = rowMasks.find(r => r.y === 198)?.ranges.filter(a => a[0] > 66 && a[0] < 894) || [];
  if (saws.some(a => a[0] < 400)) window.__thirdSawNear = true;
  if (window.__thirdSawNear && !saws.some(a => a[0] < 780)) {
    window.__thirdWaitDone = true; capture('saws-returned-right'); mark('gap-forward');
  }
}
if (state === 'gap-upper-return' && pl && pl.w <= 45) {
  send('right', false); send('left', pl.x > 618); send('jump', false);
  if (pl.y >= 315) {
    send('left', true); capture('lower-return'); mark('gap-return');
  }
}
if (state === 'gap-hole-wait') {
  release();
  if (pl && pl.y >= 280) {
    if (options.routeMode === 'push') {
      release(); capture('wait-for-column-push'); mark('gap-push-wait');
    } else {
      send('left', true); send('jump', true);
      capture('lower-return'); mark('gap-lower-entry');
    }
  }
}
if (state === 'gap-push-wait' && pl && pl.w <= 45) {
  release();
  if (pl.x <= 420 && pl.x > 390 && pl.y >= 327) {
    send('jump', true); capture('pushed-spike-jump'); mark('gap-push-jump');
  }
}
if (state === 'gap-push-jump' && pl && pl.w <= 45) {
  send('left', false); send('right', false); send('jump', stateAge() < 350);
  if (pl.x < 350 && pl.y >= 327 && stateAge() > 150) mark('gap-push-wait');
}
if (state === 'gap-lower-entry' && pl && pl.w <= 45) {
  send('left', true); send('right', false); send('jump', stateAge() < 150);
  if (stateAge() > 180) mark('gap-return');
}
if (state === 'gap-return' && pl && pl.w <= 45 && pl.h <= 45) {
  send('right', false); send('left', true); send('jump', false);
  if (options.routeMode === 'full' && pl.x <= 420 && pl.x > 390 && pl.y >= 327) {
    send('jump', true); capture('lower-spike-jump'); mark('gap-lower-jump');
  }
  if (['wait', 'hole'].includes(options.routeMode) && pl.x <= 480) {
    release(); capture('lower-checkpoint'); stop = true;
  }
  if (pl.y > 420) { release(); capture('dropped'); mark('gap-fall-watch'); }
}
if (state === 'gap-lower-jump' && pl && pl.w <= 45) {
  send('left', true); send('right', false); send('jump', stateAge() < 350);
  if (pl.x < 350 && pl.y >= 327 && stateAge() > 150) mark('gap-return');
}
if (pl && (pl.w > 45 || pl.h > 60) && !['gap-result-wait', 'start'].includes(state)) {
  release(); capture('transition'); mark('gap-result-wait');
}
if (!pl && !['gap-result-wait', 'gap-fall-watch'].includes(state) && stateAge() > 700) {
  release(); capture('actor-absent'); mark('gap-result-wait');
}
if (state === 'gap-result-wait' && stateAge() > 1800) {
  release(); capture('result-settled'); stop = true;
}
if (state === 'gap-fall-watch' && stateAge() > 1800) {
  release(); capture('fall-settled'); stop = true;
}
