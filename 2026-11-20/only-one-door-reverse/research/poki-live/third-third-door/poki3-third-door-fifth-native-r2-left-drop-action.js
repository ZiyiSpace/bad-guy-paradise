if (state === 'start') {
  release(); window.__fifthTerrain = ''; capture('entry'); mark('gap-fifth-jump-probe');
}
if (state === 'gap-fifth-jump-probe') {
  send('left', false); send('right', false); send('jump', stateAge() < 250);
  if (stateAge() > 600) {
    release(); capture('jump-result'); mark('gap-fifth-left');
  }
}
if (state === 'gap-fifth-left' && pl && pl.w <= 45 && pl.h <= 45) {
  send('left', true); send('right', false); send('jump', false);
  if (pl.x <= 204) {
    release(); capture('left-platform-edge'); mark('gap-fifth-lower-wait');
  }
}
if (state === 'gap-fifth-lower-wait') {
  release();
  if (stateAge() > 700) { capture('lower-settled'); stop = true; }
}
const signature = JSON.stringify(rowMasks);
if (signature !== window.__fifthTerrain) {
  window.__fifthTerrain = signature; capture('terrain-changed');
}
if (!pl && stateAge() > 900) { release(); capture('absent'); stop = true; }
