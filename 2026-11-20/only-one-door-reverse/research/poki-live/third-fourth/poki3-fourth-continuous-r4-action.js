if(state==='start'){
  release();capture('entry');mark('gap-initial-wait');
}
if(pl&&pl.w<=45&&pl.h>=18&&pl.h<=45){
  const gears=y=>(rowMasks.find(r=>r.y===y)?.ranges||[])
    .filter(r=>r[1]-r[0]>=3&&r[1]-r[0]<=60&&r[0]>102&&r[1]<858&&
      ![[828,852],[822,825],[852,858],[246,282],[642,678]].some(d=>d[0]===r[0]&&d[1]===r[1]));
  if(state==='gap-initial-wait'){
    release();
    const rightAt=y=>gears(y).some(r=>r[0]>740&&r[1]<842);
    if(!rightAt(120)&&!rightAt(138)&&(rightAt(72)||rightAt(36))){
      capture('right-star-high-clear');mark('gap-top');
    }
  }else if(state==='gap-top'){
    const low=[126,132,138].flatMap(gears)
      .some(r=>r[1]<pl.x&&r[1]>pl.x-70);
    send('right',false);send('jump',false);send('left',true);
    if(low&&pl.y>=111){
      send('jump',true);capture('top-star-jump');mark('gap-top-jump');
    }
    if(pl.x<=145){send('left',true);capture('left-descent');mark('gap-drop');}
    if(pl.y>145){release();capture('top-dropped');mark('gap-drop');}
  }else if(state==='gap-top-jump'){
    send('left',true);send('right',false);send('jump',stateAge()<150);
    if(stateAge()>300&&pl.y>=111)mark('gap-top');
    if(pl.y>145){release();capture('top-dropped');mark('gap-drop');}
  }else if(state==='gap-drop'){
    send('jump',false);
    if(pl.y<147)steer(110);else steer(194);
    if(pl.y>=399){release();capture('first-bottom-ledge');mark('gap-bottom');}
  }else if(state==='gap-bottom'){
    send('left',false);send('right',true);send('jump',false);
    const danger=[408,414,420,426].flatMap(gears)
      .some(r=>r[0]>pl.x+12&&r[0]<pl.x+30);
    const gap=[[312,354],[462,498],[708,750]].some(([a,b])=>pl.x>=a&&pl.x<b);
    if(pl.y>=399&&(danger||gap)){
      send('jump',true);capture(gap?'ledge-gap-jump':'bottom-star-jump');mark('gap-bottom-jump');
    }
  }else if(state==='gap-bottom-jump'){
    send('right',true);send('left',false);send('jump',stateAge()<450);
    if(stateAge()>450&&pl.y>=399)mark('gap-bottom');
  }else if(state==='gap-door-wait'){release();}
}
if(pl&&pl.w>45){release();capture('death-particles');stop=true;}
if(!pl&&state.startsWith('gap-bottom')&&door&&records.at(-2)?.player?.x>=door.x-30){
  release();capture('door-entry-animation');mark('gap-door-wait');
}
if(state==='gap-door-wait'&&stateAge()>1400){release();capture('door-result');stop=true;}
if(!pl&&state!=='gap-door-wait'&&stateAge()>1000){release();capture('death-or-transition');stop=true;}
