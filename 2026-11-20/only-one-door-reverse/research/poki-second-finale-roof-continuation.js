if(state==='start'){release();capture('entry');mark('gap-roof-jump');}
if(pl&&pl.w<=45&&pl.h>=18&&pl.h<=45){
  if(state==='gap-roof-jump'){
    send('right',true);send('left',false);send('jump',stateAge()<400);
    if(stateAge()>1500){release();capture('roof-jump-result');stop=true;}
  }
}
if(!pl&&stateAge()>1500){release();capture('death-or-transition');stop=true;}
