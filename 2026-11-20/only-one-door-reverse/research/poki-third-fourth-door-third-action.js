if (state === 'start') {
  release(); capture('entry'); window.__thirdTerrain = '';
  window.__thirdLeft = 0; mark('gap-walk');
}
if (state === 'gap-walk' && pl && pl.w <= 30 && pl.h <= 36) {
  send('right', pl.x < (options.targetX || 480));
  send('jump', !!options.holdJump);
  if (pl.x >= (options.targetX || 480)) {
    release(); capture('target'); mark('gap-settle');
  }
}
if (state === 'gap-settle') {
  release();
  if (stateAge() >= (options.settleMs || 700)) {
    capture('settled'); stop = true;
  }
}
const sig = JSON.stringify(rowMasks);
if (sig !== window.__thirdTerrain) {
  window.__thirdTerrain = sig;
  if (count % 3 === 0) capture('terrain-changed');
}
if ((!pl || pl.w > 30 || pl.h > 36) && stateAge() > 500 && state !== 'gap-absent') {
  release(); capture('absent'); mark('gap-absent');
}
if (state === 'gap-absent' && stateAge() > 700) {
  release(); capture('absent-settled'); stop = true;
}
