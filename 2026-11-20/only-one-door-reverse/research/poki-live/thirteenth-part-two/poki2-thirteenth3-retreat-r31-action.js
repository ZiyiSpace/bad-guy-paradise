if(count===1){capture('third-spawn');mark('approach');}
if(!pl||pl.w>60){
  release();
  if(state!=='actor-lost'){capture('actor-lost');mark('actor-lost');}
  if(stateAge()>1000)stop=true;
}else if(state==='approach'){
  send('right',true);
  if(pl.x>=390){release();send('left',true);capture('retreat-start');mark('retreat');}
}else if(state==='retreat'){
  send('left',true);
  if(pl.x<=300){release();capture('retreated');mark('wait');}
}else if(state==='wait'&&stateAge()>1000){
  release();capture('after-retreat');stop=true;
}
