if (state === 'start' && pl && pl.w >= 10 && pl.w <= 14 && pl.h < 32) {
  mark('left-button-flight'); send('jump',true);
} else if (state !== 'start') {
  if (held.has('jump')) send('jump',false);
  else if (pl && pl.w < 28 && pl.y >= (state === 'left-button-flight' ? 251 : pl.x > 790 ? 256 : 230) &&
    !(state === 'right-door-flight' && pl.x > 827)) send('jump',true);
  if (state === 'left-button-flight' && pl && pl.w >=18 && pl.w <28 &&
      lastSeen && lastSeen.w>=18 && lastSeen.w<28 && pl.x<90 && pl.x>lastSeen.x+2) mark('right-door-flight');
  if (state === 'right-door-flight' && pl && pl.w<28 && pl.x>827) mark('door-landing');
  if (state === 'door-landing') release();
  if (progress[3] && pl && pl.w<28) {release();mark('fourth-stage-visible');stop=true;}
  if (missing>150) {release();mark('third-missing');stop=true;}
}
