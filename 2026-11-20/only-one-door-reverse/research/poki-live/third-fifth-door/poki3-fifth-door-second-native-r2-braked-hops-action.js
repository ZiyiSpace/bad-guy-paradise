if (state === 'start') {
  release(); capture('entry'); window.__fifthSecondGround = 0;
  window.__fifthSecondTerrain = ''; mark('gap-second-walk');
}
const signature = JSON.stringify(rowMasks.filter(r => r.y >= 240 && r.y <= 324));
if (signature !== window.__fifthSecondTerrain) {
  window.__fifthSecondTerrain = signature; capture('terrain-changed');
}
if (state === 'gap-second-walk' && pl && pl.w <= 24 && pl.h <= 35) {
  send('right',true); send('left',false); send('jump',false);
  const bumpRow = rowMasks.find(r => r.y === 252);
  const bump = bumpRow && bumpRow.ranges.find(r => r[1] < 890 && r[1] > pl.x + 12 && r[0] < pl.x + 60);
  const floor = rowMasks.find(r => r.y === 288);
  const support = floor && floor.ranges.find(r => r[0] <= pl.x + 6 && r[1] > pl.x + 6);
  const gapNear = support && support[1] < 940 && support[1] - pl.x <= 36;
  if (pl.y >= 255 && (gapNear || bump)) {
    const next = support && floor.ranges.find(r => r[0] >= support[1]);
    window.__fifthSecondHopTarget = gapNear && next ? next[0] + 24 :
      support ? support[1] - 30 : pl.x + 60;
    send('jump',true); capture('jump-'+count); mark('gap-second-hop');
  }
}
if (state === 'gap-second-hop') {
  send('right',!!pl && pl.x < window.__fifthSecondHopTarget);
  send('left',false); send('jump',stateAge() < 250);
  if (pl && pl.w <= 24 && pl.h <= 35 && stateAge() >= 350 && pl.y >= 255) {
    send('jump',false); mark('gap-second-walk');
  }
}
if ((state === 'gap-second-walk' || state === 'gap-second-hop') &&
    (!pl || pl.w > 24 || pl.h > 35 || pl.y > 350) && stateAge() > 500) {
  release(); capture('absent'); mark('gap-second-absent');
}
if (state === 'gap-second-absent' && stateAge() > 1000) {
  release(); capture('absent-settled'); stop = true;
}
