if(state==='start'){
  release();capture('entry');window.__thirdStep=0;window.__thirdStable=0;
  window.__thirdTerrain='';mark('gap-third-wait');
}
if(state==='gap-third-wait'){
  release();
  const y=options.landingY[window.__thirdStep];
  window.__thirdStable=pl&&pl.w<=24&&pl.h<=35&&Math.abs(pl.y-y)<=6?
    window.__thirdStable+1:0;
  const settleMs=options.settleByStep?.[window.__thirdStep]??options.settleMs??150;
  if(stateAge()>=settleMs&&window.__thirdStable>=(options.stableFrames??4)){
    capture('landing-'+window.__thirdStep);
    if(window.__thirdStep>=options.steps.length)stop=true;
    else{window.__thirdStable=0;mark('gap-third-move');}
  }
}
if(state==='gap-third-move'&&pl&&pl.w<=24&&pl.h<=35){
  const part=options.steps[window.__thirdStep];
  send('left',part.dir==='left');send('right',part.dir==='right');
  send('jump',!!part.jump);
  if((!part.jump||stateAge()>=66)&&(part.dir==='left'?pl.x<=part.target:pl.x>=part.target)){
    capture('target-'+window.__thirdStep);release();
    if(part.jump){mark('gap-third-brake');}
    else{window.__thirdStep++;mark('gap-third-wait');}
  }
}
if(state==='gap-third-brake'){
  send('left',false);send('right',false);send('jump',stateAge()<(options.brakeMs??200));
  if(stateAge()>=(options.brakeMs??200)){release();window.__thirdStep++;mark('gap-third-wait');}
}
const sig=JSON.stringify(rowMasks.filter(r=>r.y>=144));
if(sig!==window.__thirdTerrain){window.__thirdTerrain=sig;if(count%12===0)capture('terrain-changed');}
if((!pl||pl.w>24||pl.h>35)&&stateAge()>500&&state!=='gap-third-absent'){
  release();capture('absent');mark('gap-third-absent');
}
if(state==='gap-third-absent'&&stateAge()>1000){release();capture('absent-settled');stop=true;}
