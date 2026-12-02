if (state === 'start') {release();mark('drop-under-column');}
else {
  const ceiling = state === 'drop-under-column' ? 327 : 204;
  if (held.has('jump')) send('jump',false);
  else if (pl && pl.w < 28 && pl.y >= ceiling) send('jump',true);
  if (state === 'drop-under-column' && pl && pl.w < 28 && pl.x <= 43) {
    mark('left-button-contact'); release();
  }
  if (state === 'left-button-contact' && pl && pl.w < 28 && pl.y < 270) mark('left-climb');
  if (progress[2] && pl && pl.w <= 14 && pl.h < 32) {release();mark('third-stage-ready');stop=true;}
  if (missing > 80) {release();mark('left-missing');stop=true;}
}
