if(state==='start'){release();capture('entry');mark('gap-roof-back');}
if(pl&&pl.w<=45&&pl.h>=18&&pl.h<=45){
  const wall=rowMasks.find(r=>r.y===108)?.ranges.find(r=>
    r[0]>pl.x-30&&r[1]-r[0]>=200);
  if(state==='gap-roof-back'){
    if(wall){
      steer(wall[0]-90);
      if(Math.abs(pl.x-(wall[0]-90))<=6){
        release();capture('last-button-location');mark('gap-roof-wait');
      }
    }
  }else if(state==='gap-roof-wait'){
    release();if(stateAge()>200){send('jump',true);mark('gap-roof-stomp');}
  }else if(state==='gap-roof-stomp'){
    send('jump',stateAge()<400);
    if(stateAge()>700&&pl.y>=363&&pl.y<=369){
      release();capture('last-button-stomp');mark('gap-roof-forward');
    }
  }else if(state==='gap-roof-forward'){
    send('right',true);
    if(stateAge()>2000){release();capture('roof-result');stop=true;}
  }
}
if(!pl&&stateAge()>1500){release();capture('death-or-transition');stop=true;}
