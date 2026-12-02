if (state === 'start') {
  release(); capture('entry'); mark('gap-bottom-walk');
}
if (state === 'gap-bottom-walk' && pl && pl.w <= 24 && pl.h <= 35) {
  send('right', true); send('left', false); send('jump', false);
  if (pl.x >= (options.walkTarget || 690)) {
    release(); capture('right-stub-approach'); mark('gap-pre-jump');
  }
}
if (state === 'gap-pre-jump') {
  release();
  if (stateAge() > 500) mark('gap-stub-jump');
}
if (state === 'gap-stub-jump' && pl && pl.w <= 24 && pl.h <= 35) {
  send('right', true); send('left', false); send('jump', stateAge() < 250);
  if (pl.x >= (options.jumpTarget || 717)) {
    release(); capture('right-stub-jump'); mark('gap-settle');
  }
}
if (state === 'gap-settle') {
  release();
  if (stateAge() > 900) { capture('right-stub-settled'); stop = true; }
}
if ((!pl || pl.w > 24 || pl.h > 35) && stateAge() > 500 && state !== 'gap-absent') {
  release(); capture('absent'); mark('gap-absent');
}
if (state === 'gap-absent' && stateAge() > 1000) {
  release(); capture('absent-settled'); stop = true;
}
