if (state === 'start') {
  release(); window.__fifthTerrain = ''; capture('entry'); mark('gap-fifth-jump-probe');
}
if (state === 'gap-fifth-jump-probe') {
  send('left', false); send('right', false); send('jump', stateAge() < 250);
  if (stateAge() > 600) {
    release(); capture('jump-result'); mark('gap-fifth-neutral');
  }
}
if (state === 'gap-fifth-neutral') {
  release();
  if (stateAge() > 900 && rowMasks.every(row => row.ranges.length === 0)) {
    capture('transition'); mark('gap-fifth-result');
  }
  if (stateAge() > 20000) { capture('neutral-watch-complete'); stop = true; }
}
const signature = JSON.stringify(rowMasks);
if (signature !== window.__fifthTerrain) {
  window.__fifthTerrain = signature; capture('terrain-changed');
}
if (state === 'gap-fifth-result' && stateAge() > 1800) {
  release(); capture('result-settled'); stop = true;
}
