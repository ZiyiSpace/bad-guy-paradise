if (state === 'start') {
  release(); window.__fourthDoorTerrain = '';
  capture('entry'); mark(options.walkEdge ? 'gap-walk-edge' : 'gap-first-jump');
}
if (state === 'gap-walk-edge' && pl && pl.w <= 24 && pl.h <= 35) {
  send('left', false); send('right', true); send('jump', false);
  if (pl.x >= 84) { capture('jump-takeoff'); mark('gap-first-jump'); }
}
if (state === 'gap-first-jump' && pl && pl.w <= 24 && pl.h <= 35) {
  send('left', false);
  send('right', options.routeMode !== 'jump-only');
  const jumpDown = options.routeMode === 'double-jump' ?
    (stateAge() < 230 || stateAge() >= 330 && stateAge() < 650) :
    options.heldLanding || options.routeMode === 'held-jump' || stateAge() < 250;
  send('jump', jumpDown);
  if (options.routeMode === 'jump-only' ? stateAge() > 500 :
      pl.x >= (options.routeMode === 'held-jump' ? 870 : options.firstTarget || 186)) {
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
