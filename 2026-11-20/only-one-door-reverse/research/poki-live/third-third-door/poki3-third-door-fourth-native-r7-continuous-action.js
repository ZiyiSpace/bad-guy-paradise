if (state === 'start') {
  release(); window.__thirdFourthTerrain = '';
  capture('entry'); mark(options.routeMode === 'upper-button' ? 'gap-upper-button' :
    options.routeMode === 'ladder' ? 'gap-ladder-climb' :
    options.routeMode === 'lower-sweep' ? 'gap-lower-right' :
    options.routeMode === 'first-lower' ? 'gap-fourth-right' : 'gap-fourth-left');
}
if (state === 'gap-upper-button' && pl && pl.w <= 45 && pl.h <= 45) {
  send('right', true); send('left', false); send('jump', false);
  if (pl.x >= 870) {
    release(); capture('upper-button-touch'); mark('gap-upper-button-wait');
  }
}
if (state === 'gap-upper-button-wait') {
  release();
  if (stateAge() > 800) { capture('upper-button-settled'); stop = true; }
}
if (state === 'gap-ladder-climb' && pl && pl.w <= 45 && pl.h <= 45) {
  send('right', pl.x < 834); send('left', false); send('jump', stateAge() % 500 < 220);
  if (pl.y <= 78 && pl.x >= 822) {
    release(); capture('ladder-top'); mark('gap-ladder-settle');
  }
}
if (state === 'gap-ladder-settle') {
  release();
  if (stateAge() > 700) { capture('ladder-top-settled'); stop = true; }
}
if (state === 'gap-lower-right' && pl && pl.w <= 45 && pl.h <= 45) {
  send('right', true); send('left', false); send('jump', false);
  if (pl.x >= (options.routeMode === 'full' ? 714 : 696)) {
    release();
    capture('lower-right-turn'); mark(options.routeMode === 'full' ? 'gap-right-button-wait' : 'gap-lower-left');
  }
}
if (state === 'gap-lower-left' && pl && pl.w <= 45 && pl.h <= 45) {
  send('left', true); send('right', false); send('jump', false);
  if (pl.x <= (options.routeMode === 'full' ? 240 : 246)) {
    release();
    capture('lower-left-turn'); mark(options.routeMode === 'full' ? 'gap-left-button-wait' : 'gap-lower-exit-right');
  }
}
if (state === 'gap-lower-exit-right' && pl && pl.w <= 45 && pl.h <= 45) {
  send('right', true); send('left', false); send('jump', false);
  if (pl.x >= 804) {
    release(); capture('ladder-approach');
    if (options.continueLadder) mark('gap-ladder-climb'); else stop = true;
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
    capture('first-lower-platform');
    if (options.routeMode === 'full') mark('gap-lower-right'); else stop = true;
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
  if (stateAge() > 700) {
    capture('left-settled');
    if (options.routeMode === 'full') mark('gap-fourth-right'); else stop = true;
  }
}
if (state === 'gap-right-button-wait') {
  release();
  if (stateAge() > 250) { capture('right-button-settled'); mark('gap-lower-left'); }
}
if (state === 'gap-left-button-wait') {
  release();
  if (stateAge() > 250) { capture('left-button-settled'); mark('gap-lower-exit-right'); }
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
