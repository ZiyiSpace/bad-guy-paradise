if(count===1)window.twelfthCeiling={last:null,stable:0};
const q=window.twelfthCeiling;
if(pl&&q.last&&Math.abs(pl.y-q.last.y)<1)q.stable++;else q.stable=0;
q.last=pl;
if(state==='start'){release();capture('right-shore-entry');mark('idle');}
if(state==='idle'&&stateAge()>400&&pl&&q.stable>=3){
  send('jump',true);send('left',true);mark('approach-ceiling');
}
if(state==='approach-ceiling'&&pl&&pl.x<=732){
  send('left',false);capture('under-protrusion');mark('rise-under-protrusion');
}
if(state==='rise-under-protrusion'&&pl){
  steer(732);
  if(pl.y<=84){capture('ceiling-contact');send('jump',false);mark('after-contact');}
}
if(state==='after-contact'&&stateAge()>1200){release();capture('after-contact');stop=true;}
if(count>30&&!pl&&state!=='idle'){release();capture('actor-disappear');mark('actor-disappear');stop=true;}
