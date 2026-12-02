if (state === 'start') {
  release(); window.__thirdDoorTerrain = '';
  capture('entry'); mark('gap-forward');
}
const signature = JSON.stringify(rowMasks.filter(r => r.y >= 72));
if (signature !== window.__thirdDoorTerrain) {
  window.__thirdDoorTerrain = signature; capture('terrain-changed');
}
if (state === 'gap-forward' && pl && pl.w <= 45 && pl.h <= 45) {
  send('right', true); send('left', false); send('jump', false);
  if (pl.y >= 300 && options.stage === 1) {
    send('right', false); send('left', true); capture('lower-return'); mark('gap-return');
  }
  if (pl.y > 420) { release(); capture('dropped'); mark('gap-fall-watch'); }
}
if (state === 'gap-return' && pl && pl.w <= 45 && pl.h <= 45) {
  send('right', false); send('left', true); send('jump', false);
  if (pl.y > 420) { release(); capture('dropped'); mark('gap-fall-watch'); }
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
