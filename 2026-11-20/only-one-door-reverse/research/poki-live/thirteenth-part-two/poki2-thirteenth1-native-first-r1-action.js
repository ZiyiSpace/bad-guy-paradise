if(count===1){capture('entry');mark('walk');}
if(!pl){release();capture('actor-lost');mark('actor-lost');stop=true;}
else if(state==='walk'){
  send('right',true);
  if(pl.x>=180){send('jump',true);capture('jump-first');mark('first-jump');}
}else if(state==='first-jump'){
  send('right',pl.x<315);
  if(pl.x>=315){release();capture('after-first');mark('inspect');}
}else if(state==='inspect'&&stateAge()>1000){
  release();capture('inspection-end');stop=true;
}
