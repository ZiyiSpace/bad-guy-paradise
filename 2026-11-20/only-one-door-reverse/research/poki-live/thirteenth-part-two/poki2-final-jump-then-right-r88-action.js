if(state==='start'){release();capture('entry');mark('gap-wait');}
if(pl&&pl.w<=45&&pl.h>=18&&pl.h<=45){
  if(state==='gap-wait'){
    release();if(stateAge()>200){send('jump',true);mark('gap-jump-start');}
  }else if(state==='gap-jump-start'){
    send('jump',stateAge()<180);
    if(pl.y<=348){capture('takeoff');send('right',true);mark('gap-flight');}
    if(stateAge()>700){release();capture('no-takeoff');stop=true;}
  }else if(state==='gap-flight'){
    send('right',true);if(stateAge()>100)send('jump',false);
    if(stateAge()>500&&pl.y>=363&&pl.y<=369){
      release();capture('gap-land');mark('land-wait');
    }
  }else if(state==='land-wait'){
    release();if(stateAge()>150){capture('stable-land');stop=true;}
  }
}
if(!pl&&stateAge()>1500){release();capture('death-or-transition');stop=true;}
