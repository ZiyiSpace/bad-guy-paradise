if (state === 'start' && pl && (pl.x > 800 || ['bait', 'final'].includes(options.routeMode)) &&
    pl.w <= 45 && pl.h <= 45) {
  release(); window.__fifthTerrain = ''; window.__fifthJump = 0;
  window.__fifthJumpFrame = -100;
  window.__fifthEmpty = false;
  window.__fifthColumnCleared = false; window.__fifthColumnRose = false;
  window.__fifthFinal = false;
  capture('entry'); mark(['fixed', 'regenerate', 'full'].includes(options.routeMode) ?
    'gap-stair-fixed' : options.routeMode === 'wall' ? 'gap-wall-walk' :
      options.routeMode === 'bait' ? 'gap-bait-left' :
        options.routeMode === 'final' ? 'gap-final-steer' : 'gap-stair-left');
}
const signature = JSON.stringify(rowMasks.filter(r => r.y >= 108));
if (signature !== window.__fifthTerrain && state !== 'gap-result-wait') {
  window.__fifthTerrain = signature; capture('terrain-changed');
}
if (state.startsWith('gap-bait') && rowMasks.find(r => r.y === 234)?.ranges
    .some(a => a[0] === 444 && a[1] === 480)) window.__fifthColumnRose = true;
if (state === 'gap-bait-left' && pl) {
  send('jump', true); send('left', true); send('right', false);
  if (pl.x <= 507) {
    send('left', false); send('right', true); capture('bait-turn'); mark('gap-bait-right');
  }
}
if (state === 'gap-bait-right' && pl) {
  send('jump', stateAge() < 150); send('left', false); send('right', pl.x < 528);
  if (pl.x >= 528) { release(); capture('bait-return'); mark('gap-bait-wait'); }
}
if (state === 'gap-bait-wait') {
  release();
  const raised = rowMasks.find(r => r.y === 234)?.ranges.some(a => a[0] === 444 && a[1] === 480);
  if (window.__fifthColumnRose && !raised && pl && pl.y >= 255 && pl.y <= 261 &&
      stateAge() > 350) {
    window.__fifthColumnCleared = true;
    send('left', true); mark('gap-cleared-edge');
  }
}
if (state === 'gap-cleared-edge' && pl) {
  send('left', true); send('right', false); send('jump', false);
  if (pl.x <= 531) {
    send('jump', true); capture('bait-cleared-jump'); mark('gap-stair-air');
  }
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
    release(); capture('wall-restored-columns');
    if (options.routeMode === 'full') mark('gap-stair-left'); else stop = true;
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
  if (['regenerate', 'full'].includes(options.routeMode) && pl.x <= 630) {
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
  if (window.__fifthEmpty && options.routeMode === 'full') mark('gap-wall-walk');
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
  if (['hop', 'full', 'bait'].includes(options.routeMode) && (ahead || narrowEdge || stopped)) {
    send('jump', true); capture('stair-jump'); mark('gap-stair-air');
  }
  if (options.routeMode === 'full' && !window.__fifthColumnCleared &&
      pl.x > 480 && pl.x <= 540 && pl.y >= 255 && pl.y <= 264) {
    send('jump', true); send('left', true); send('right', false);
    capture('bait-rise-jump'); mark('gap-bait-left');
  }
  if (pl.y > 480) { release(); capture('dropped'); mark('gap-fall-watch'); }
}
if (state === 'gap-column-edge' && pl && pl.w <= 45) {
  send('jump', false); send('right', false); send('left', pl.x > 522);
  if (pl.x <= 522) { release(); capture('bait-rise-edge'); mark('gap-column-wait'); }
}
if (state === 'gap-column-wait') {
  release();
  const raised = rowMasks.find(r => r.y === 234)?.ranges.some(a => a[0] === 444 && a[1] === 480);
  if (raised) window.__fifthColumnRose = true;
  if (window.__fifthColumnRose && !raised) {
    window.__fifthColumnCleared = true;
    send('jump', true); send('left', true); capture('settled-column-jump'); mark('gap-stair-air');
  }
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
  if (options.routeMode === 'full' && !window.__fifthFinal && pl.x <= 192) {
    window.__fifthFinal = true;
    send('left', false); send('right', true); send('jump', false);
    capture('final-pillar-turn'); mark('gap-final-steer');
  }
}
if (state === 'gap-final-steer' && pl) {
  send('left', pl.x > 216); send('right', pl.x < 198); send('jump', false);
  if (pl.x >= 198 && pl.x <= 216) {
    release(); capture('wait-hidden-lift'); mark('gap-final-lift');
  }
  if (pl.x >= 225 && pl.y >= 111 && pl.y <= 120 && stateAge() > 250) {
    send('jump', true); send('left', true);
    capture('mount-raised-lift'); mark('gap-final-mount');
  }
}
if (state === 'gap-final-mount' && pl) {
  send('left', pl.x > 207); send('right', false); send('jump', stateAge() < 350);
  if (pl.x <= 207) { release(); capture('brake-on-lift'); mark('gap-final-lift'); }
}
if (state === 'gap-final-lift') {
  release();
  if (pl && pl.x >= 225 && pl.y >= 111 && pl.y <= 120) mark('gap-final-steer');
  if (pl && pl.x >= 192 && pl.x <= 228 && pl.y <= 81 &&
      pl.y + pl.h >= 105 && stateAge() > 200) {
    send('jump', true); send('left', true); capture('lift-at-door'); mark('gap-final-exit');
  }
}
if (state === 'gap-final-exit') {
  send('jump', stateAge() < 350); send('left', true); send('right', false);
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
