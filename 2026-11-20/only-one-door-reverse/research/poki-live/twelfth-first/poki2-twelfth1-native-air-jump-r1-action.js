if(count===1)window.twelfthRoute={stable:0,last:null,lastJump:-9999,taps:0};
const q=window.twelfthRoute;
if(pl&&q.last&&Math.abs(pl.y-q.last.y)<1)q.stable++;else q.stable=0;
q.last=pl;
if(state==='start'){release();capture('entry-twelfth');mark('idle');}
if(state==='idle'&&stateAge()>500&&pl&&q.stable>=3){send('right',true);mark('cross');}
if(state==='cross'){
  if(pl&&pl.y>=246&&performance.now()-q.lastJump>220){
    send('jump',true);q.lastJump=performance.now();q.taps++;capture('jump-'+q.taps);
  }
  if(performance.now()-q.lastJump>100)send('jump',false);
  if(pl&&pl.x>=849){release();capture('right-end');mark('right-wait');}
}
if(state==='right-wait'&&stateAge()>1000){capture('right-stable');stop=true;}
if(count>30&&!pl){
  release();capture('actor-disappear');mark('actor-disappear');stop=true;
}
