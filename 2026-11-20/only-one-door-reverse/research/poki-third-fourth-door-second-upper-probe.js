if (state === 'start') {
  release(); capture('upper-entry'); mark('gap-upper-walk');
}
const upperRow = rowMasks.find(r => r.y === 180);
const movingBlock = upperRow && upperRow.ranges.find(r => r[0] >= 250 && r[0] < 430);
if (state === 'gap-upper-walk' && pl) {
  send('left', pl.x > (options.upperLeftTarget || 330));
  if (pl.x <= (options.upperLeftTarget || 330)) {
    release(); capture('left-safe-target'); mark('gap-upper-block');
  }
}
if (state === 'gap-upper-block') {
  release();
  if (movingBlock && pl && pl.w <= 24 && pl.h <= 35 &&
      movingBlock[1] >= 375 && pl.x >= 372 && pl.x < 408) {
    capture('block-push-takeoff'); mark('gap-upper-jump');
  }
}
if (state === 'gap-upper-jump' && pl && pl.w <= 24 && pl.h <= 35) {
  send('jump', stateAge() < 500);
  if (pl.y <= 174) window.__upperAboveBlock = true;
  send('right', !!window.__upperAboveBlock && pl.x < 396);
  if (pl.x >= 396 && stateAge() >= 66) {
    send('right', false);
    if (pl.y <= 153) {
      capture('block-height'); mark('gap-upper-land');
    }
  }
}
if (state === 'gap-upper-land') {
  release();
  if (stateAge() >= 200 && pl && Math.abs(pl.y - 151) <= 4 && pl.w <= 24 && pl.h <= 35) {
    capture('block-landing'); mark('gap-upper-final-jump');
  }
}
if (state === 'gap-upper-final-jump' && pl && pl.w <= 24 && pl.h <= 35) {
  send('jump', stateAge() < 400); send('right', pl.x < 438);
  if (pl.x >= 438 && pl.y <= 118) {
    release(); capture('top-floor-height'); mark('gap-upper-top-land');
  }
}
if (state === 'gap-upper-top-land') {
  release();
  if (stateAge() >= 200 && pl && Math.abs(pl.y - 115) <= 4 && pl.w <= 24 && pl.h <= 35) {
    capture('top-floor-landing'); mark('gap-upper-door');
  }
}
if (state === 'gap-upper-door' && pl && pl.w <= 24 && pl.h <= 35) {
  send('right', pl.x < 720);
  if (pl.x >= 720) {
    release(); capture('door-arrival'); mark('gap-upper-door-wait');
  }
}
if (state === 'gap-upper-door-wait' && stateAge() > 800) {
  release(); capture('door-result'); stop = true;
}
const terrainSignature = JSON.stringify(rowMasks.filter(r => r.y >= 144 && r.y <= 216));
if (terrainSignature !== window.__fourthSecondUpperTerrain) {
  window.__fourthSecondUpperTerrain = terrainSignature;
  if (!options.leanUpper || count % 6 === 0) capture('upper-terrain');
}
if ((!pl || pl.w > 24 || pl.h > 35) && stateAge() > 500 && state !== 'gap-absent') {
  release(); capture('absent'); mark('gap-absent');
}
if (state === 'gap-absent' && stateAge() > 1000) {
  release(); capture('absent-settled'); stop = true;
}
