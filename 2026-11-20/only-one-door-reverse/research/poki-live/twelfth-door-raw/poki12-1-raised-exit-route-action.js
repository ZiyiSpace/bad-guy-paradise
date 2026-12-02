if (state === 'start' && pl && pl.w >= 10 && pl.w <= 14 && pl.h < 32) {
  mark('flight-start'); send('jump', true);
}
if (['flight-start', 'flying', 'landing'].includes(state)) {
  if (held.has('jump')) send('jump', false);
  else if (pl && pl.w < 28 && pl.y >= (pl.x > 600 ? 198 : 306) && pl.x < 886) send('jump', true);
  if (state === 'flight-start' && pl && pl.w >= 18 && pl.w < 28) mark('flying');
  if (state === 'flying' && pl && pl.x >= 860) { release(); mark('landing'); }
  if (pl && pl.x > 390 && pl.x < 415 && !images.some(i=>i.state==='mid-flight')) {
    images.push({state:'mid-flight',pixels:ctx.getImageData(0,0,960,540)});
  }
  if (progress[1] && pl && pl.w <= 14 && pl.h < 32) { release(); mark('second-stage-ready'); stop=true; }
  if (missing > 60) {release(); mark('flight-failed'); stop=true;}
}
