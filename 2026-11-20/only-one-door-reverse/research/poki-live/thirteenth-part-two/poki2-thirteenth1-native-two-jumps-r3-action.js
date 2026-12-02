if(count===1){capture('entry');mark('walk');}
if(!pl||pl.w>60){release();capture('actor-lost');mark('actor-lost');stop=true;}
else if(state==='walk'){
  send('right',true);
  if(pl.x>=132){send('jump',true);capture('jump-first');mark('first-jump');}
}else if(state==='first-jump'){
  if(pl.x>=216){release();capture('between-teeth');mark('first-land');}
}else if(state==='first-land'){
  if(pl.y>=255){send('right',true);send('jump',true);capture('jump-second');mark('second-jump');}
}else if(state==='second-jump'){
  if(pl.x>=330){release();capture('after-second');mark('inspect');}
}else if(state==='inspect'&&stateAge()>1000){
  release();capture('inspection-end');stop=true;
}
