// Ride the visible floor and jump as a rising front block reaches head height.
const floorRow=rowMasks.find(r=>r.y===342);
const bases=floorRow?.ranges.filter(r=>r[1]-r[0]>=60&&r[0]<850)||[];
const base=bases.find(r=>pl&&pl.x>=r[0]-12&&pl.x<r[1])||bases.at(-1);
const bump=rowMasks.find(r=>r.y===300)?.ranges.find(r=>r[1]-r[0]>=30&&r[0]<850);
if(state==='start'){release();capture('entry');window.__sixthThirdJumps=0;mark('gap-sixth-third-start');}
if(state==='gap-sixth-third-start'&&pl){
  send('right',pl.x<102);
  if(pl.x>=102){release();capture('motion-started');mark('gap-sixth-third-ride');}
}
if(state==='gap-sixth-third-ride'){
  release();
  if(pl&&base){
    const center=window.__sixthThirdJumps>=1?base[1]-30:(base[0]+base[1])/2;
    send('right',pl.x<center-12);send('left',pl.x>center+12);
  }
  if(pl&&bump&&((bump[0]>pl.x&&bump[0]-pl.x<90)||
    (window.__sixthThirdJumps>=1&&bump[1]<=pl.x&&pl.x-bump[1]<90))){
    window.__sixthThirdFromBehind=bump[1]<=pl.x;
    release();capture('rising-bump-'+window.__sixthThirdJumps);
    mark('gap-sixth-third-jump');
  }
}
if(state==='gap-sixth-third-jump'&&pl&&base){
  send('right',!window.__sixthThirdFromBehind&&pl.x<base[1]-24);
  send('left',false);send('jump',true);
  if(stateAge()>180){release();window.__sixthThirdJumps++;
    capture('bump-jump-'+window.__sixthThirdJumps);mark('gap-sixth-third-land');}
}
if(state==='gap-sixth-third-land'){
  release();
  if(pl&&pl.x>=810&&pl.x<860&&pl.y>=252&&pl.y<=264){
    capture('exit-block');mark('gap-sixth-third-exit-jump');
  }
  if(pl&&Math.abs(pl.y-294)<=6&&stateAge()>180){
    capture('bump-land-'+window.__sixthThirdJumps);mark('gap-sixth-third-ride');
  }
}
if(state==='gap-sixth-third-exit-jump'&&pl){
  send('right',pl.x<884);send('left',false);send('jump',true);
  if(pl.x>=884){release();capture('exit-jump-target');mark('gap-sixth-third-exit-land');}
}
if(state==='gap-sixth-third-exit-land'){
  release();
}
if((!pl||pl.w>24||pl.h>35)&&stateAge()>500&&state!=='gap-sixth-third-absent'){
  release();capture('absent');mark('gap-sixth-third-absent');
}
if(state==='gap-sixth-third-absent'&&stateAge()>1000){
  release();capture('absent-settled');stop=true;
}
