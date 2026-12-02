if (state === 'start') {
  release(); window.__thirdThirdTerrain = '';
  capture('entry'); mark('gap-top-forward');
}
const signature = JSON.stringify(rowMasks.filter(r => r.y >= 54));
if (signature !== window.__thirdThirdTerrain) {
  window.__thirdThirdTerrain = signature; capture('terrain-changed');
}
if (state === 'gap-top-forward' && pl && pl.w <= 45 && pl.h <= 45) {
  send('right', true); send('left', false); send('jump', false);
  if (pl.x >= 744) { release(); capture('top-right-checkpoint'); stop = true; }
  if (pl.y >= 120) { release(); capture('first-drop'); stop = true; }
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
