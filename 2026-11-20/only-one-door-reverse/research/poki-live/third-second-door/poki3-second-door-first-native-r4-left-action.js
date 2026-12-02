if(state==='start'){release();capture('entry');mark('gap-left');}
if(state==='gap-left'&&pl&&pl.w<=45){
  send('left',true);send('right',false);send('jump',false);
}
if((!pl||pl.w>45)&&state==='gap-left'){
  release();capture('left-result-start');mark('gap-result-wait');
}
if(state==='gap-result-wait'&&stateAge()>1800){release();capture('left-result-settled');stop=true;}
