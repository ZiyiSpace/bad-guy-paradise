if(state==='start'){release();capture('entry');send('jump',true);mark('gap-high-jump');}
if(pl&&pl.w<=45&&pl.h>=18&&pl.h<=45){
  if(state==='gap-high-jump'){
    send('jump',stateAge()<900);
    if(pl.y<=294){capture('column-height-cleared');send('right',true);mark('gap-high-flight');}
    if(stateAge()>1400){release();capture('full-jump-result');stop=true;}
  }else if(state==='gap-high-flight'){
    send('right',true);send('jump',stateAge()<300);
    if(stateAge()>1800){release();capture('roof-passage-result');stop=true;}
  }
}
if(!pl&&stateAge()>1500){release();capture('death-or-transition');stop=true;}
