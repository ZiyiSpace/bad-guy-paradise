if(state==='start'){
  release();capture('entry');mark('gap-initial-wait');
}
if(pl&&pl.w<=45&&pl.h>=18&&pl.h<=45){
  const gears=y=>(rowMasks.find(r=>r.y===y)?.ranges||[])
    .filter(r=>r[1]-r[0]>=3&&r[1]-r[0]<=60&&r[0]>20&&r[1]<810);
  if(state==='gap-initial-wait'){
    release();
    const leftAt=y=>gears(y).some(r=>r[0]>170&&r[1]<300);
    if(!leftAt(216)&&!leftAt(234)&&leftAt(180)){
      capture('outer-star-high-clear');mark('gap-cross');
    }
  }else if(state==='gap-cross'){
    send('right',true);send('left',false);send('jump',false);
    const near=[234,240,246].flatMap(gears)
      .filter(r=>r[0]>pl.x+12&&r[0]<pl.x+65);
    if(pl.y>=222&&near.length){
      send('jump',true);capture('low-star-jump');mark('gap-jump');
    }
    if(pl.x>=837){
      release();capture('right-door-return-wait');mark('gap-return-wait');
    }
  }else if(state==='gap-jump'){
    send('right',true);send('left',false);send('jump',stateAge()<150);
    if(stateAge()>300&&pl.y>=222)mark('gap-cross');
  }else if(state==='gap-return-wait'){
    release();
    if(door&&door.x>780&&door.y>205){
      steer(door.x);capture('door-returned');mark('gap-return-enter');
    }
  }else if(state==='gap-return-enter'){
    if(door)steer(door.x);else release();
  }else if(state==='gap-door-wait'){release();}
}
if(pl&&pl.w>45){release();capture('death-particles');stop=true;}
if(!pl&&state!=='gap-door-wait'&&door&&records.at(-2)?.player?.x>=door.x-30){
  release();capture('door-entry-animation');mark('gap-door-wait');
}
if(state==='gap-door-wait'&&stateAge()>1400){
  release();capture('door-result');stop=true;
}
if(!pl&&state!=='gap-door-wait'&&stateAge()>1000){
  release();capture('death-or-transition');stop=true;
}
