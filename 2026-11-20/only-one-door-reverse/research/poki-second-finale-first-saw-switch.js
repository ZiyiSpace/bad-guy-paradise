if(state==='start'){release();capture('entry');mark('left-run');}
if(pl&&pl.w<=45&&pl.h>=18&&pl.h<=45){
  if(state==='left-run'){
    send('left',true);send('right',false);
    const under=rowMasks.find(r=>r.y===396)?.ranges.find(r=>r[0]<=pl.x+6&&r[1]>pl.x+6);
    if(under&&under[0]>40&&pl.x<=under[0]+60){
      release();capture('gap-stand');mark('gap-wait');
    }
  }else if(state==='gap-wait'){
    release();if(stateAge()>200){send('jump',true);mark('gap-jump-start');}
  }else if(state==='gap-jump-start'){
    send('jump',stateAge()<180);
    if(pl.y<=348){capture('takeoff');send('left',true);mark('gap-flight');}
    if(stateAge()>700){release();capture('no-takeoff');stop=true;}
  }else if(state==='gap-flight'){
    send('left',true);if(stateAge()>100)send('jump',false);
    if(stateAge()>500&&pl.y>=351&&pl.y<=369){
      release();capture('left-gap-land');mark('land-wait');
    }
  }else if(state==='land-wait'){
    release();if(stateAge()>150){capture('stable-left');stop=true;}
  }
}
if(!pl&&stateAge()>1500){release();capture('death-or-transition');stop=true;}
