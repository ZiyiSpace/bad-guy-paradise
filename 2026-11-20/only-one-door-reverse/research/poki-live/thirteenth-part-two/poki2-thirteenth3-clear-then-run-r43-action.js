if(count===1){capture('third-spawn');mark('approach');}
if(progress[3]){release();capture('fourth-entry');mark('successor');stop=true;}
else if(!pl||pl.w>60){
  release();
  if(state!=='actor-lost'){capture('actor-lost');mark('actor-lost');}
  if(stateAge()>1000)stop=true;
}else if(state==='approach'){
  send('right',true);
  if(pl.x>=390){release();send('left',true);capture('retreat-start');mark('retreat');}
}else if(state==='retreat'){
  send('left',true);
  if(pl.x<=60){release();capture('retreated');mark('wait');}
}else if(state==='wait'&&stateAge()>500&&
  !rowMasks.some(m=>m.y===354&&m.ranges.some(r=>r[0]<850&&r[1]-r[0]<=18))){
  send('right',true);send('jump',true);capture('outside-block-jump');mark('jump');
}else if(state==='jump'){
  send('right',true);
  if(stateAge()>180)send('jump',false);
  if(stateAge()>650){release();capture('tooth-cleared');mark('door');}
}else if(state==='door'){
  send('right',true);
}
