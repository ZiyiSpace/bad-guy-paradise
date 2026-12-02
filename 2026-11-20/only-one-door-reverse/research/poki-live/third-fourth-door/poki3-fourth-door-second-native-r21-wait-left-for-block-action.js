if (state === 'start') {
  release(); capture('upper-entry'); mark('gap-upper-walk');
}
const upperRow = rowMasks.find(r => r.y === 180);
const movingBlock = upperRow && upperRow.ranges.find(r => r[0] >= 250 && r[0] < 430);
if (state === 'gap-upper-walk' && pl) {
  send('left', pl.x > 330);
  if (pl.x <= 330) {
    release(); capture('left-safe-target'); mark('gap-upper-block');
  }
}
if (state === 'gap-upper-block') {
  release();
  if (movingBlock && movingBlock[0] >= 387) {
    capture('block-arrived'); mark('gap-upper-open-pit');
  }
}
if (state === 'gap-upper-open-pit' && pl) {
  send('right', true);
  if (pl.x >= 360) {
    release(); capture('pit-takeoff'); mark('gap-upper-jump');
  }
}
if (state === 'gap-upper-jump' && pl) {
  send('jump', stateAge() < 250); send('right', pl.x < 402);
  if (pl.x >= 402 && stateAge() >= 66) {
    send('right', false);
    if (pl.y <= 153) {
      capture('block-height'); mark('gap-upper-land');
    }
  }
}
if (state === 'gap-upper-land') {
  release();
  if (stateAge() >= 200) {
    capture('block-landing'); stop = true;
  }
}
const terrainSignature = JSON.stringify(rowMasks.filter(r => r.y >= 144 && r.y <= 216));
if (terrainSignature !== window.__fourthSecondUpperTerrain) {
  window.__fourthSecondUpperTerrain = terrainSignature; capture('upper-terrain');
}
if ((!pl || pl.w > 24 || pl.h > 35) && stateAge() > 500 && state !== 'gap-absent') {
  release(); capture('absent'); mark('gap-absent');
}
if (state === 'gap-absent' && stateAge() > 1000) {
  release(); capture('absent-settled'); stop = true;
}
