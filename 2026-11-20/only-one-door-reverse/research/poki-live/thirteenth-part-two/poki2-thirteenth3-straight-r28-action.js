if(count===1){capture('third-spawn');mark('approach');}
if(progress[3]){release();capture('fourth-entry');mark('successor');stop=true;}
else if(!pl||pl.w>60){
  release();
  if(state!=='actor-lost'){capture('actor-lost');mark('actor-lost');}
  if(stateAge()>1200)stop=true;
}else{
  send('right',true);
}
