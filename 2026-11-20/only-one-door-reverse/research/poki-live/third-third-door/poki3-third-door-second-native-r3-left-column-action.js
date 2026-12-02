if (state === 'start') {
  release(); window.__thirdSecondTerrain = '';
  capture('entry'); mark('gap-forward');
}
const signature = JSON.stringify(rowMasks.filter(r => r.y >= 72));
if (signature !== window.__thirdSecondTerrain) {
  window.__thirdSecondTerrain = signature; capture('terrain-changed');
}
if (state === 'gap-forward' && pl && pl.w <= 45 && pl.h <= 45) {
  const leftProbe = ['left-probe', 'left-column'].includes(options.routeMode);
  send('right', !leftProbe); send('left', leftProbe); send('jump', false);
  if (leftProbe && pl.x <= 390) {
    if (options.routeMode === 'left-probe') {
      release(); capture('left-checkpoint'); stop = true;
    } else if (pl.x <= 270) {
      release(); capture('column-wait'); mark('gap-column-wait');
    }
  }
  if (pl.x >= 660) {
    release(); capture('over-opening'); mark('gap-fall-neutral');
  }
}
if (state === 'gap-column-wait') {
  release();
  if (stateAge() > 300) { capture('column-checkpoint'); stop = true; }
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
