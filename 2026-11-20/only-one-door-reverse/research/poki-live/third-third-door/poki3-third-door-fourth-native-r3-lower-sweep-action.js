if (state === 'start') {
  release(); window.__thirdFourthTerrain = '';
  capture('entry'); mark(options.routeMode === 'lower-sweep' ? 'gap-lower-right' :
    options.routeMode === 'first-lower' ? 'gap-fourth-right' : 'gap-fourth-left');
}
if (state === 'gap-lower-right' && pl && pl.w <= 45 && pl.h <= 45) {
  send('right', true); send('left', false); send('jump', false);
  if (pl.x >= 696) {
    send('right', false); send('left', true);
    capture('lower-right-turn'); mark('gap-lower-left');
  }
}
if (state === 'gap-lower-left' && pl && pl.w <= 45 && pl.h <= 45) {
  send('left', true); send('right', false); send('jump', false);
  if (pl.x <= 246) {
    send('left', false); send('right', true);
    capture('lower-left-turn'); mark('gap-lower-exit-right');
  }
}
if (state === 'gap-lower-exit-right' && pl && pl.w <= 45 && pl.h <= 45) {
  send('right', true); send('left', false); send('jump', false);
  if (pl.x >= 804) {
    release(); capture('ladder-approach'); stop = true;
  }
}
if (state === 'gap-fourth-right' && pl && pl.w <= 45 && pl.h <= 45) {
  send('right', true); send('left', false); send('jump', false);
  if (pl.x >= 330) {
    release(); capture('middle-opening'); mark('gap-fourth-fall');
  }
}
if (state === 'gap-fourth-fall') {
  release();
  if (pl && pl.y >= 183 && pl.w <= 45 && stateAge() > 200) {
    capture('first-lower-platform'); stop = true;
  }
}
const signature = JSON.stringify(rowMasks.filter(r => r.y >= 72));
if (signature !== window.__thirdFourthTerrain) {
  window.__thirdFourthTerrain = signature; capture('terrain-changed');
}
if (state === 'gap-fourth-left' && pl && pl.w <= 45 && pl.h <= 45) {
  send('left', true); send('right', false); send('jump', false);
  if (pl.x <= 168) {
    release(); capture('left-edge-checkpoint'); mark('gap-fourth-wait');
  }
}
if (state === 'gap-fourth-wait') {
  release();
  if (stateAge() > 700) { capture('left-settled'); stop = true; }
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
