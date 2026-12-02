if (state === 'start' && pl && pl.x > 800 && pl.w <= 45 && pl.h <= 45) {
  release(); window.__fifthTerrain = ''; window.__fifthJump = 0;
  window.__fifthJumpFrame = -100;
  window.__fifthEmpty = false;
  capture('entry'); mark(['fixed', 'regenerate'].includes(options.routeMode) ?
    'gap-stair-fixed' : options.routeMode === 'wall' ? 'gap-wall-walk' : 'gap-stair-left');
}
const signature = JSON.stringify(rowMasks.filter(r => r.y >= 108));
if (signature !== window.__fifthTerrain && state !== 'gap-result-wait') {
  window.__fifthTerrain = signature; capture('terrain-changed');
}
if (state === 'gap-wall-walk' && pl && pl.w <= 45) {
  send('left', false); send('right', true); send('jump', false);
  if (pl.x >= 870) {
    send('right', false); send('jump', true); capture('wall-jump'); mark('gap-wall-air');
  }
}
if (state === 'gap-wall-air') {
  send('jump', stateAge() < 350); send('right', false); send('left', false);
  const columns = rowMasks.find(r => r.y === 360)?.ranges || [];
  if (columns.some(a => a[0] === 660 && a[1] === 696)) {
    release(); capture('wall-restored-columns'); stop = true;
  }
}
if (state === 'gap-stair-fixed' && pl && pl.w <= 45 && pl.h <= 45) {
  send('left', true); send('right', false);
  const targets = [747, 675, 603, 531, 459, 387, 315, 243, 171];
  send('jump', count - window.__fifthJumpFrame < 3);
  if (window.__fifthJump < targets.length &&
      pl.x <= targets[window.__fifthJump] && count - window.__fifthJumpFrame > 6) {
    window.__fifthJump++; window.__fifthJumpFrame = count;
    send('jump', true); capture('fixed-step-jump-' + window.__fifthJump);
  }
  if (options.routeMode === 'regenerate' && pl.x <= 630) {
    send('left', false); send('right', true); send('jump', false);
    capture('turn-back'); mark('gap-return-bank');
  }
}
if (state === 'gap-return-bank' && pl && pl.w <= 45) {
  send('left', false); send('right', pl.x < 810); send('jump', false);
  if (pl.x >= 810 && pl.y >= 363) {
    release(); capture('bank-wait'); mark('gap-regenerate-wait');
  }
}
if (state === 'gap-regenerate-wait') {
  release();
  const columns = rowMasks.find(r => r.y === 360)?.ranges || [];
  if (!columns.some(a => a[0] >= 138 && a[1] <= 714)) window.__fifthEmpty = true;
  if (window.__fifthEmpty && columns.some(a => a[0] >= 650 && a[0] <= 666 &&
      a[1] >= 690 && a[1] <= 702)) {
    capture('columns-restored'); stop = true;
  }
}
if (state === 'gap-stair-left' && pl && pl.w <= 45 && pl.h <= 45) {
  send('left', true); send('right', false); send('jump', false);
  const foot = pl.y + pl.h;
  const ahead = rowMasks.filter(r => r.y >= foot - 54 && r.y < foot - 9)
    .some(r => r.ranges.some(a => a[1] <= pl.x + 6 && a[1] >= pl.x - 42));
  const narrowEdge = rowMasks.some(r => r.y >= foot - 3 && r.y <= foot + 9 &&
    r.ranges.some(a => a[1] - a[0] < 45 && a[0] < pl.x + 15 &&
      a[1] > pl.x + 3 && pl.x <= a[0] + 18));
  const previous = records.at(-6)?.player;
  const stopped = previous && Math.abs(previous.x - pl.x) < 3 &&
    Math.abs(previous.y - pl.y) < 3 && stateAge() > 300;
  if (options.routeMode === 'hop' && (ahead || narrowEdge || stopped)) {
    send('jump', true); capture('stair-jump'); mark('gap-stair-air');
  }
  if (pl.y > 480) { release(); capture('dropped'); mark('gap-fall-watch'); }
}
if (state === 'gap-stair-air' && pl && pl.w <= 45 && pl.h <= 45) {
  send('left', true); send('right', false);
  send('jump', stateAge() < 350);
  const previous = records.at(-2)?.player;
  const stable = previous && Math.abs(previous.y - pl.y) <= 3;
  const foot = pl.y + pl.h;
  const supported = rowMasks.some(r => r.y >= foot - 3 && r.y <= foot + 9 &&
    r.ranges.some(a => a[0] < pl.x + 15 && a[1] > pl.x + 3));
  if (stateAge() > 150 && stable && supported) {
    send('jump', false); mark('gap-stair-left');
  }
}
if ((!pl || pl.w > 45 || pl.h > 60) && state !== 'gap-result-wait' && state !== 'start') {
  release(); capture('result-start'); mark('gap-result-wait');
}
if (state === 'gap-result-wait' && stateAge() > 1800) {
  release(); capture('result-settled'); stop = true;
}
if (state === 'gap-fall-watch' && stateAge() > 1500) {
  release(); capture('fall-settled'); stop = true;
}
