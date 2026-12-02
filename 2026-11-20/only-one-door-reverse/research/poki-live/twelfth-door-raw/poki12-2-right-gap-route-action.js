if (state === 'start' && pl && pl.w >= 10 && pl.w <= 14 && pl.h < 32) {
  mark('second-flight-start'); send('jump', true);
} else if (state !== 'start') {
  if (held.has('jump')) send('jump', false);
  else if (pl && pl.w < 28 && pl.y >= 231) send('jump', true);
  if (pl && pl.w < 28 && pl.x > 690 && state === 'second-flight-start') mark('right-structures');
  if (pl && pl.w < 28 && lastSeen && pl.x < lastSeen.x - 5) mark('moved-left');
  if (state === 'moved-left' && pl && pl.x < 80) {release();mark('left-exit-approach');stop=true;}
  if (pl && pl.w < 28 && pl.x > 910) {release();mark('far-right-boundary');stop=true;}
  if (missing > 70) {release();mark('second-missing');stop=true;}
}
