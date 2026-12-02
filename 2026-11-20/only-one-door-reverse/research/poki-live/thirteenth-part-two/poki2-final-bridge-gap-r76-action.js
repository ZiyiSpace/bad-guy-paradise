if(state==='start'){release();capture('entry');mark('gap-run');}
if(pl&&pl.w<=45&&pl.h>=18&&pl.h<=45){
  if(state==='gap-run'){
    send('right',true);send('left',false);
    const under=rowMasks.find(r=>r.y===396)?.ranges.find(r=>r[0]<=pl.x+6&&r[1]>pl.x+6);
    if(under&&under[1]<900&&pl.x>=under[1]-36){
      send('jump',true);capture('gap-takeoff');mark('gap-jump');
    }
  }else if(state==='gap-jump'){
    send('right',true);
    if(stateAge()>120)send('jump',false);
    if(stateAge()>500&&pl.y>=363&&pl.y<=369){
      release();capture('gap-land');mark('land-wait');
    }
  }else if(state==='land-wait'){
    release();if(stateAge()>150){capture('stable-land');stop=true;}
  }
}
if(!pl&&stateAge()>1500){release();capture('death-or-transition');stop=true;}
