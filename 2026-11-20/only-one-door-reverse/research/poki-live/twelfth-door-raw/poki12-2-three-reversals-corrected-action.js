if (state === 'start' && pl && pl.w >= 10 && pl.w <= 14 && pl.h < 32) {
  mark('right-middle-flight'); send('jump', true);
} else if (state !== 'start') {
  const target = state === 'left-under-column' ? (pl && pl.x < 240 ? 328 : 231) :
    state === 'right-upper-flight' ? 148 : state === 'left-door-flight' ? 214 : 231;
  if (held.has('jump')) send('jump',false);
  else if (pl && pl.w < 28 && pl.y >= target &&
    !(state === 'left-door-flight' && pl.x < 90)) send('jump',true);
  if (pl && pl.w >= 18 && pl.w < 28 && pl.h >= 22 && lastSeen &&
      lastSeen.w >= 18 && lastSeen.w < 28) {
    if (state === 'right-middle-flight' && pl.x > 680 && pl.x < lastSeen.x - 2) mark('left-under-column');
    else if (state === 'left-under-column' && pl.x < 90 && pl.x > lastSeen.x + 2) mark('right-upper-flight');
    else if (state === 'right-upper-flight' && pl.x > 680 && pl.x < lastSeen.x - 2) mark('left-door-flight');
  }
  if (progress[2] && pl && pl.w <= 14 && pl.h < 32) {release();mark('third-stage-ready');stop=true;}
  if (missing > 150) {release();mark('second-missing');stop=true;}
}
