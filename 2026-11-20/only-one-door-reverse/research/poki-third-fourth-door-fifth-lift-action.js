if (state === 'start') {
  release(); capture('entry'); window.__fifthLiftStable = 0;
  window.__fifthLiftTerrain = ''; mark('gap-lift-wait');
}
const terrainSignature = JSON.stringify(rowMasks);
if (terrainSignature !== window.__fifthLiftTerrain) {
  window.__fifthLiftTerrain = terrainSignature; capture('terrain-changed');
}
if (state === 'gap-lift-wait') {
  release();
  const returned = pl && pl.w <= 24 && pl.h <= 35 && pl.y >= 72 && pl.y <= 81;
  window.__fifthLiftStable = returned ? window.__fifthLiftStable + 1 : 0;
  if (window.__fifthLiftStable >= 12 && stateAge() >= 1000) {
    capture('lift-returned'); mark('gap-lift-exit');
  }
  if (stateAge() > 14000) { capture('lift-timeout'); stop = true; }
}
if (state === 'gap-lift-exit') {
  send('right', true);
  if (pl && pl.x >= 870) {
    release(); capture('door-target'); mark('gap-exit-wait');
  }
  if ((!pl || pl.w > 24 || pl.h > 35) && stateAge() >= 500) {
    release(); capture('exit-absent'); mark('gap-exit-wait');
  }
}
if (state === 'gap-exit-wait' && stateAge() > 1000) {
  release(); capture('exit-settled'); stop = true;
}
