// Visible actor and moving floor only; climb the two staircase corridors.
const targets=[738,702,666,630,594,342,306,270,234,198];
const landings=[258,222,186,150,114,258,222,186,150,114];
const base=rowMasks.find(r=>r.y===324)?.ranges.find(r=>r[1]-r[0]>=90);
if(state==='start'){
  release();window.__sixthSecondStep=0;window.__sixthSecondStable=0;
  capture('entry');mark('gap-sixth-second-follow');
}
if(state==='gap-sixth-second-follow'&&pl&&pl.w<=24&&pl.h<=35&&base){
  const threshold=window.__sixthSecondStep===0?780:384;
  send('right',false);send('jump',false);
  send('left',pl.x-base[0]>=(window.__sixthSecondStep===0?42:90));
  if(pl.x<=threshold){release();capture('stairs-approach-'+window.__sixthSecondStep);mark('gap-sixth-second-jump');}
}
if(state==='gap-sixth-second-jump'&&pl&&pl.w<=24&&pl.h<=35){
  send('left',true);send('right',false);send('jump',true);
  if(stateAge()>=66&&pl.x<=targets[window.__sixthSecondStep]){
    release();capture('jump-target-'+window.__sixthSecondStep);mark('gap-sixth-second-brake');
  }
}
if(state==='gap-sixth-second-brake'){
  send('left',false);send('right',false);send('jump',stateAge()<66);
  if(stateAge()>=66){release();mark('gap-sixth-second-land');}
}
if(state==='gap-sixth-second-land'){
  release();
  window.__sixthSecondStable=pl&&pl.w<=24&&pl.h<=35&&
    Math.abs(pl.y-landings[window.__sixthSecondStep])<=6?window.__sixthSecondStable+1:0;
  if(window.__sixthSecondStable>=2){
    capture('stairs-landing-'+window.__sixthSecondStep);
    window.__sixthSecondStable=0;window.__sixthSecondStep++;
    if(window.__sixthSecondStep===5||window.__sixthSecondStep===10)mark('gap-sixth-second-top-wait');
    else mark('gap-sixth-second-jump');
  }
}
if(state==='gap-sixth-second-top-wait'){
  release();
  const edge=window.__sixthSecondStep===5?522:210;
  if(base&&base[0]<=edge){
    capture('floor-ready-'+window.__sixthSecondStep);mark('gap-sixth-second-drop');
  }
}
if(state==='gap-sixth-second-drop'&&pl&&pl.w<=24&&pl.h<=35){
  const left=window.__sixthSecondStep===5,target=left?546:210;
  send('right',!left&&pl.x<target);send('jump',false);send('left',left&&pl.x>target);
  if(left?pl.x<=target:pl.x>=target){release();mark('gap-sixth-second-drop-land');}
}
if(state==='gap-sixth-second-drop-land'){
  release();
  if(pl&&pl.w<=24&&pl.h<=35&&Math.abs(pl.y-294)<=6){
    capture('drop-land-'+window.__sixthSecondStep);
    mark(window.__sixthSecondStep===5?'gap-sixth-second-follow':'gap-sixth-second-exit');
  }
}
if(state==='gap-sixth-second-exit'){
  send('left',!!pl&&(pl.x<=66||base&&(base[0]===0||pl.x-base[0]>=90)));
  send('right',false);send('jump',false);
}
if((!pl||pl.w>24||pl.h>35)&&stateAge()>500&&state!=='gap-sixth-second-absent'){
  release();capture('absent');mark('gap-sixth-second-absent');
}
if(state==='gap-sixth-second-absent'&&stateAge()>1000){
  release();capture('absent-settled');stop=true;
}
