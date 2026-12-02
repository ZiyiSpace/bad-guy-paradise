if (state === 'start' && pl && pl.x > 800 && pl.w <= 45 && pl.h <= 45) {
  release(); window.__fifthTerrain = ''; capture('entry'); mark('gap-stair-left');
}
const signature = JSON.stringify(rowMasks.filter(r => r.y >= 108));
if (signature !== window.__fifthTerrain && state !== 'gap-result-wait') {
  window.__fifthTerrain = signature; capture('terrain-changed');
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
