if(!window.fifthRoute)window.fifthRoute={last:null,stable:0};
const q=window.fifthRoute;
if(pl&&q.last&&Math.abs(pl.y-q.last.y)<1)q.stable++;else q.stable=0;
q.last=pl;
if(state==='start'){
  release();capture('entry-fifth');mark('idle');
}
if(state==='idle'&&stateAge()>1500){
  capture('idle-fifth');send('right',true);mark('first-run');
}
if(state==='first-run'&&pl&&pl.x>=111){
  capture('first-takeoff');send('jump',true);mark('first-jump');
}
if(state==='first-jump'){
  if(stateAge()>170)send('jump',false);
  if(pl&&pl.x>=207){send('right',false);mark('first-land');}
}
if(state==='first-land'&&pl&&q.stable>=3){
  capture('first-stable');release();stop=true;
}
if(count>30&&!pl&&state!=='first-land'){
  release();capture('missing-actor');mark('missing-actor');stop=true;
}
