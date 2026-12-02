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
  if (options.routeMode === 'full-drop' && pl.x >= 726) {
    send('right', false); send('left', false); send('jump', true);
    capture('upper-drop-input'); mark('gap-upper-drop');
  }
  if (pl.y >= 120) { release(); capture('first-drop'); stop = true; }
}
if (state === 'gap-upper-drop') {
  send('right', false); send('left', false); send('jump', stateAge() % 500 < 220);
  if (pl && pl.w <= 45 && pl.y >= 183 && stateAge() > 150) {
    release(); capture('first-safe-gap'); mark('gap-first-left');
  }
}
if (state === 'gap-first-left' && pl && pl.w <= 45 && pl.h <= 45) {
  send('left', true); send('right', false); send('jump', false);
  if (pl.x <= 588) {
    send('left', false); send('jump', true);
    capture('first-shelf-drop-input'); mark('gap-second-drop');
  }
}
if (state === 'gap-second-drop') {
  send('left', false); send('right', false); send('jump', stateAge() % 500 < 220);
  if (pl && pl.w <= 45 && pl.y >= 255 && stateAge() > 150) {
    release(); capture('second-safe-gap'); mark('gap-second-right');
  }
}
if (state === 'gap-second-right' && pl && pl.w <= 45 && pl.h <= 45) {
  send('right', true); send('left', false); send('jump', false);
  if (pl.x >= 714) {
    send('right', false); send('jump', true);
    capture('second-shelf-drop-input'); mark('gap-third-drop');
  }
}
if (state === 'gap-third-drop') {
  send('left', false); send('right', false); send('jump', stateAge() % 500 < 220);
  if (pl && pl.w <= 45 && pl.y >= 327 && stateAge() > 150) {
    release(); capture('third-safe-area'); mark('gap-third-drop-pause');
  }
}
if (state === 'gap-third-drop-pause') {
  release();
  if (stateAge() > 180) {
    send('jump', true); capture('third-shelf-drop-input'); mark('gap-exit-drop');
  }
}
if (state === 'gap-exit-drop') {
  send('left', false); send('right', false); send('jump', stateAge() % 500 < 220);
  if (pl && pl.w <= 45 && pl.y >= 429 && stateAge() > 150) {
    release(); capture('exit-floor'); mark('gap-exit-right');
  }
}
if (state === 'gap-exit-right' && pl && pl.w <= 45 && pl.h <= 45) {
  send('right', true); send('left', false); send('jump', false);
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
