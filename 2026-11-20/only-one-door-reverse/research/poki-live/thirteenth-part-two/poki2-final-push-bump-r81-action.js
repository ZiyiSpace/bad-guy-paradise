if(state==='start'){release();capture('entry');mark('left-approach');}
if(pl&&pl.w<=45&&pl.h>=18&&pl.h<=45){
  if(state==='left-approach'){
    send('left',true);
    if(pl.x<=186){send('jump',true);mark('left-jump');}
  }else if(state==='left-jump'){
    steer(78);send('jump',stateAge()<120);
    if(stateAge()>650){release();capture('left-land');mark('push');}
  }else if(state==='push'){
    send('right',true);send('left',false);
    if(pl.x>=294){release();capture('pushed-bump');mark('wait');}
  }else if(state==='wait'){
    release();if(stateAge()>150){capture('stable-bump');stop=true;}
  }
}
if(!pl&&stateAge()>1500){release();capture('death-or-transition');stop=true;}
