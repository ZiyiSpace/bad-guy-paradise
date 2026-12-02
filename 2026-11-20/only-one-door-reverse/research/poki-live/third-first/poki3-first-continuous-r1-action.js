if(state==='start'){release();capture('entry');mark('gap-top');}
if(pl&&pl.w<=45&&pl.h>=18&&pl.h<=45){
  if(state==='gap-top'){
    send('right',true);send('left',false);
    send('jump',pl.x>300&&count%18<2);
    if(pl.y>=210){release();capture('middle-landing');mark('gap-middle');}
  }else if(state==='gap-middle'){
    send('left',true);send('right',false);send('jump',count%18<2);
    if(pl.y>=350){release();capture('bottom-landing');mark('gap-bottom');}
  }else if(state==='gap-bottom'){
    send('right',true);send('left',false);send('jump',count%18<2);
    if(door&&pl.x>=door.x-10){release();capture('door-contact');mark('gap-door-wait');}
  }else if(state==='gap-door-wait'){
    release();if(stateAge()>800){capture('door-result');stop=true;}
  }
}
if(pl&&pl.w>45){release();capture('death-particles');stop=true;}
if(!pl&&stateAge()>1000){release();capture('death-or-transition');stop=true;}
