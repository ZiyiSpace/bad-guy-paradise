if (state === 'start') {
  release(); window.__fourthDoorTerrain = '';
  capture('entry'); mark('gap-first-jump');
}
if (state === 'gap-first-jump' && pl && pl.w <= 45 && pl.h <= 45) {
  send('left', false);
  send('right', options.routeMode !== 'jump-only');
  send('jump', stateAge() < 250);
  if (options.routeMode === 'jump-only' ? stateAge() > 500 : pl.x >= 186) {
    release(); capture('first-jump-result'); mark('gap-wait');
  }
}
if (state === 'gap-wait') {
  release();
  if (stateAge() > 1000) { capture('settled'); stop = true; }
}
const signature = JSON.stringify(rowMasks.filter(r => r.y >= 144));
if (signature !== window.__fourthDoorTerrain) {
  window.__fourthDoorTerrain = signature; capture('terrain-changed');
}
if (!pl && stateAge() > 700 && state !== 'gap-absent') {
  release(); capture('absent'); mark('gap-absent');
}
if (state === 'gap-absent' && stateAge() > 1000) {
  release(); capture('absent-settled'); stop = true;
}
