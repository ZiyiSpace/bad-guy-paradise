if(count===1)window.fifthRoute={
  last:null,stable:0,polarity:1,switchAt:0,wrong:0,jump:0,target:114,
  landings:[210,318,426,534,642,750,876],
  takeoffs:[114,222,330,438,546,654,762]
};
const q=window.fifthRoute;
const previous=q.last;
if(pl&&previous&&Math.abs(pl.y-previous.y)<1)q.stable++;else q.stable=0;
if(pl&&previous&&state!=='idle'&&performance.now()-q.switchAt>180){
  const dx=pl.x-previous.x;
  const keySign=held.has('right')?1:held.has('left')?-1:0;
  if(keySign&&dx*keySign*q.polarity<-1.5)q.wrong++;else if(Math.abs(dx)>1.5)q.wrong=0;
  if(q.wrong>=2){
    q.polarity*=-1;q.switchAt=performance.now();q.wrong=0;
    capture('direction-flip-'+count);
  }
}
q.last=pl;
const control=target=>{
  if(!pl)return;
  const sign=pl.x<target-3?1:pl.x>target+3?-1:0;
  send('right',sign*q.polarity>0);send('left',sign*q.polarity<0);
};
if(state==='start'){release();capture('entry-fifth');mark('idle');}
if(state==='idle'&&stateAge()>400&&pl&&q.stable>=3){mark('run');}
if(state==='run'){
  control(q.takeoffs[q.jump]);
  if(pl&&Math.abs(pl.x-q.takeoffs[q.jump])<6&&q.stable>=3){
    capture('takeoff-'+q.jump);send('jump',true);mark('jump');
  }
}
if(state==='jump'){
  control(q.landings[q.jump]);
  if(stateAge()>170)send('jump',false);
  if(pl&&stateAge()>350&&pl.y>=252&&q.stable>=3&&
      Math.abs(pl.x-q.landings[q.jump])<15){
    release();capture('landing-'+q.jump);q.jump++;
    if(q.jump>=q.landings.length)mark('door-run');else mark('settle');
  }
}
if(state==='settle'&&stateAge()>80)mark('run');
if(state==='door-run'){control(876);}
if(state==='door-run'&&!pl){
  release();capture('door-disappear');mark('successor-wait');
}
if(state==='successor-wait'&&stateAge()>800){
  capture('successor');release();stop=true;
}
if(count>30&&!pl&&state!=='successor-wait'&&state!=='door-run'){
  release();capture('missing-actor');mark('missing-actor');stop=true;
}
