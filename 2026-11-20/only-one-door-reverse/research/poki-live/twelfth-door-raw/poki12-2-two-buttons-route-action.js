if (state === 'start' && pl && pl.w >= 10 && pl.w <= 14 && pl.h < 32) {
  mark('second-flight-start'); send('jump', true);
} else if (state !== 'start') {
  if (held.has('jump')) send('jump', false);
  else if (pl && pl.w < 28 && pl.y >=
    (state === 'left-button-contact' || state === 'left-climb' ? 200 :
      state === 'moved-left' && pl.x < 240 ? 328 : 231)) send('jump', true);
  if (pl && pl.w < 28 && pl.x > 690 && state === 'second-flight-start') mark('right-structures');
  if (state === 'right-structures' && pl && pl.w < 28 && lastSeen && pl.x < lastSeen.x - 2) mark('moved-left');
  if (state === 'moved-left' && pl && pl.w < 28 && pl.x <= 43) mark('left-button-contact');
  if (state === 'left-button-contact' && pl && pl.w < 28 && pl.y < 280) mark('left-climb');
  if (progress[2] && pl && pl.w <= 14 && pl.h < 32) {release();mark('third-stage-ready');stop=true;}
  if (pl && pl.w < 28 && pl.x > 910) {release();mark('far-right-boundary');stop=true;}
  if (missing > 150) {release();mark('second-missing');stop=true;}
}
