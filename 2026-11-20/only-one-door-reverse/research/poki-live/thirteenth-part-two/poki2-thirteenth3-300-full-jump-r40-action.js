if(count===1){capture('third-spawn');mark('approach');}
if(progress[3]){release();capture('fourth-entry');mark('successor');stop=true;}
else if(!pl||pl.w>60){
  release();
  if(state!=='actor-lost'){capture('actor-lost');mark('actor-lost');}
  if(stateAge()>1200)stop=true;
}else if(state==='approach'){
  send('right',true);
  if(pl.x>=300){send('jump',true);capture('sweeper-jump');mark('sweeper-jump');}
}else if(state==='sweeper-jump'){
  if(stateAge()>500)send('jump',false);
  send('right',true);
  if(pl.x>=486){release();capture('sweeper-after');mark('door');}
}else if(state==='door'){
  send('right',true);
}
