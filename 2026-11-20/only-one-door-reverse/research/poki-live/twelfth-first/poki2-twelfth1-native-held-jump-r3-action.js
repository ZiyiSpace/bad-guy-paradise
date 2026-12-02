if(count===1)window.twelfthRoute={stable:0,last:null};
const q=window.twelfthRoute;
if(pl&&q.last&&Math.abs(pl.y-q.last.y)<1)q.stable++;else q.stable=0;
q.last=pl;
if(state==='start'){release();capture('entry-twelfth');mark('idle');}
if(state==='idle'&&stateAge()>500&&pl&&q.stable>=3){
  send('right',true);send('jump',true);capture('held-takeoff');mark('cross');
}
if(state==='cross'){
  if(pl&&pl.y<=120&&held.has('jump')){send('jump',false);capture('release-high');}
  if(pl&&pl.y>=180&&!held.has('jump')){send('jump',true);capture('hold-low');}
  if(pl&&pl.x>=849){release();capture('right-end');mark('right-wait');}
}
if(state==='right-wait'&&stateAge()>1000){capture('right-stable');stop=true;}
if(count>30&&!pl&&state!=='idle'){release();capture('actor-disappear');mark('actor-disappear');stop=true;}
