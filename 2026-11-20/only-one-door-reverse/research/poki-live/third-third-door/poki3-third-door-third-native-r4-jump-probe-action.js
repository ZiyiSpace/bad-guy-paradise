if (state === 'start') {
  release(); window.__thirdThirdTerrain = '';
  capture('entry'); mark(options.routeMode === 'jump-probe' ? 'gap-jump-probe' : 'gap-top-forward');
}
if (state === 'gap-jump-probe') {
  send('jump', stateAge() < 250);
  if (pl && stateAge() > 900 && pl.w <= 45 && pl.h <= 45) {
    release(); capture('jump-probe-survived'); stop = true;
  }
}
const signature = JSON.stringify(rowMasks.filter(r => r.y >= 54));
if (signature !== window.__thirdThirdTerrain) {
  window.__thirdThirdTerrain = signature; capture('terrain-changed');
}
if (state === 'gap-top-forward' && pl && pl.w <= 45 && pl.h <= 45) {
  send('right', true); send('left', false); send('jump', false);
  if (options.routeMode === 'top-forward' && pl.x >= 744) {
    release(); capture('top-right-checkpoint'); stop = true;
  }
  if (options.routeMode === 'first-drop' && pl.x >= 798) {
    release(); capture('top-opening'); mark('gap-first-fall');
  }
  if (options.routeMode === 'turn-drop' && pl.x >= 786) {
    send('right', false); send('left', true);
    capture('top-turn'); mark('gap-first-turn');
  }
  if (pl.y >= 120) { release(); capture('first-drop'); stop = true; }
}
if (state === 'gap-first-turn' && pl && pl.w <= 45 && pl.h <= 45) {
  send('right', false); send('left', true); send('jump', false);
  if (pl.x <= 732) {
    release(); capture('first-turn-checkpoint'); mark('gap-first-fall');
  }
}
if (state === 'gap-first-fall') {
  release();
  if (pl && pl.y >= 147 && pl.w <= 45 && stateAge() > 180) {
    capture('first-shelf-checkpoint'); stop = true;
  }
}
if (pl && (pl.w > 45 || pl.h > 60) && !['gap-result', 'start'].includes(state)) {
  release(); capture('transition'); mark('gap-result');
}
if (!pl && stateAge() > 700 && state !== 'gap-result') {
  release(); capture('absent'); mark('gap-result');
}
if (state === 'gap-result' && stateAge() > 1200) {
  release(); capture('settled'); stop = true;
}
