if(state==='start'){release();capture('entry');mark('gap-high-back');}
if(pl&&pl.w<=45&&pl.h>=18&&pl.h<=45){
  if(state==='gap-high-back'){
    const wall=rowMasks.find(r=>r.y===108)?.ranges.find(r=>r[0]>pl.x&&r[1]-r[0]>=200);
    if(wall){
      steer(wall[0]-54);
      if(Math.abs(pl.x-(wall[0]-54))<=6){
        release();capture('jump-clearance');mark('gap-high-wait');
      }
    }
  }else if(state==='gap-high-wait'){
    release();if(stateAge()>150){send('jump',true);mark('gap-high-jump');}
  }else if(state==='gap-high-jump'){
    send('jump',stateAge()<900);
    if(pl.y<=288){capture('column-height-cleared');send('right',true);mark('gap-high-flight');}
    if(stateAge()>1400){release();capture('full-jump-result');stop=true;}
  }else if(state==='gap-high-flight'){
    send('right',true);send('jump',stateAge()<300);
    if(stateAge()>1800){release();capture('roof-passage-result');stop=true;}
  }
}
if(!pl&&stateAge()>1500){release();capture('death-or-transition');stop=true;}
