if (state === 'start') window.__fifthFirstColumnsSeen = false;
const columnRow = rowMasks.find(r => r.y === 252);
const rightColumnVisible = columnRow && columnRow.ranges.some(r => r[0] >= 462 && r[0] < 650);
if (rightColumnVisible) window.__fifthFirstColumnsSeen = true;
if (state === 'gap-route-wait' && window.__fourthSecondStep >= options.steps.length) {
  release(); capture('last-left-landing'); mark('gap-column-watch');
}
if (window.__fifthFirstColumnsSeen && !rightColumnVisible &&
    (state === 'gap-column-watch' || !state.startsWith('gap-column-')) &&
    pl && pl.w <= 24 && pl.h >= 18 && pl.h <= 35) {
  release(); capture('right-column-gone'); mark('gap-column-wait');
}
if (state === 'gap-column-wait') {
  release();
  const floor = rowMasks.find(r => r.y === 360);
  const right = floor && floor.ranges.find(r => r[0] >= 462);
  if (right && right[0] <= 498 && pl && pl.y <= 336) {
    capture('gap-restored'); mark(pl.x >= 498 ? 'gap-column-exit' : 'gap-column-hop');
  }
}
if (state === 'gap-column-hop') {
  send('right',true); send('jump',stateAge() < 250);
  if (pl && pl.x >= 504) {
    send('jump',false); mark('gap-column-exit');
  }
}
if (state === 'gap-column-exit') {
  send('right',true); send('jump',false);
  if ((!pl || pl.w > 24 || pl.h > 35) && stateAge() > 500) {
    release(); capture('exit-absent'); mark('gap-column-settle');
  }
}
if (state === 'gap-column-settle' && stateAge() > 1000) {
  release(); capture('exit-settled'); stop = true;
}
