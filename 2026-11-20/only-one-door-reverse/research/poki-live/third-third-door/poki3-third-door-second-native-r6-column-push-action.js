if (state === 'start') {
  release(); window.__thirdSecondTerrain = '';
  capture('entry'); mark('gap-forward');
}
const signature = JSON.stringify(rowMasks.filter(r => r.y >= 72));
if (signature !== window.__thirdSecondTerrain) {
  window.__thirdSecondTerrain = signature; capture('terrain-changed');
}
if (state === 'gap-forward' && pl && pl.w <= 45 && pl.h <= 45) {
  const leftProbe = ['left-probe', 'left-column', 'full', 'push'].includes(options.routeMode);
  send('right', !leftProbe); send('left', leftProbe); send('jump', false);
  if (leftProbe && pl.x <= 390) {
    if (options.routeMode === 'left-probe') {
      release(); capture('left-checkpoint'); stop = true;
    } else if (pl.x <= 270) {
      release(); capture('column-wait');
      mark(options.routeMode === 'push' ? 'gap-column-push' :
        options.routeMode === 'full' ? 'gap-bump-jump' : 'gap-column-wait');
    }
  }
  if (!leftProbe && pl.x >= 660) {
    release(); capture('over-opening'); mark('gap-fall-neutral');
  }
}
if (state === 'gap-column-wait') {
  release();
  if (stateAge() > 300) { capture('column-checkpoint'); stop = true; }
}
if (state === 'gap-column-push' && pl && pl.w <= 45 && pl.h <= 45) {
  release();
  if (pl.x >= 492 && pl.x < 528 && pl.y >= 216) {
    send('jump', true); capture('pushed-spike-jump'); mark('gap-pushed-jump');
  }
  if (pl.y >= 327) mark('gap-lower-return');
}
if (state === 'gap-pushed-jump' && pl && pl.w <= 45 && pl.h <= 45) {
  send('left', false); send('right', false); send('jump', stateAge() < 350);
  if (pl.x > 582 && pl.y >= 216 && stateAge() > 180) mark('gap-column-push');
}
if (state === 'gap-bump-jump' && pl && pl.w <= 45 && pl.h <= 45) {
  send('right', true); send('left', false); send('jump', stateAge() < 150);
  if (stateAge() > 180) mark('gap-spike-approach');
}
if (state === 'gap-spike-approach' && pl && pl.w <= 45 && pl.h <= 45) {
  send('right', true); send('left', false); send('jump', false);
  if (pl.x >= 498) {
    send('jump', true); capture('upper-spike-jump'); mark('gap-upper-spike-jump');
  }
}
if (state === 'gap-upper-spike-jump' && pl && pl.w <= 45 && pl.h <= 45) {
  send('right', true); send('left', false); send('jump', stateAge() < 350);
  if (pl.x >= 600) mark('gap-to-opening');
}
if (state === 'gap-to-opening' && pl && pl.w <= 45 && pl.h <= 45) {
  send('right', true); send('left', false); send('jump', false);
  if (pl.x >= 660) {
    release(); capture('opening-fall'); mark('gap-full-fall');
  }
}
if (state === 'gap-full-fall') {
  release();
  if (pl && pl.y >= 327 && pl.w <= 45) mark('gap-lower-return');
}
if (state === 'gap-lower-return' && pl && pl.w <= 45 && pl.h <= 45) {
  send('left', true); send('right', false); send('jump', false);
}
if (state === 'gap-fall-neutral') {
  release();
  if (pl && pl.y >= 300 && stateAge() > 1200) {
    capture('lower-checkpoint'); stop = true;
  }
}
if (pl && (pl.w > 45 || pl.h > 60) && !['gap-result', 'start'].includes(state)) {
  release(); capture('transition'); mark('gap-result');
}
if (!pl && stateAge() > 700 && state !== 'gap-result') {
  release(); capture('absent'); mark('gap-result');
}
if (state === 'gap-result' && stateAge() > 1200) {
  release(); capture('settled'); stop = true;
}
