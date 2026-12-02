if(state==='start'){release();capture('entry');mark('bump-jump');}
if(pl&&pl.w<=45&&pl.h>=18&&pl.h<=45){
  if(state==='bump-jump'){
    const bump=rowMasks.find(r=>r.y===360)?.ranges.find(r=>r[1]-r[0]>=42&&r[1]-r[0]<=51);
    steer(bump?bump[0]+18:366);send('jump',stateAge()<120);
    if(stateAge()>550&&pl.y>=327&&pl.y<=333&&bump&&pl.x>=bump[0]+8){
      release();capture('bump-top');mark('bump-wait');
    }
  }else if(state==='bump-wait'){
    release();if(stateAge()>140){send('right',true);send('jump',true);mark('square-jump');}
  }else if(state==='square-jump'){
    steer(402);send('jump',stateAge()<120);
    if(stateAge()>450&&pl.y>=291&&pl.y<=297){
      release();capture('square-top');mark('square-wait');
    }
  }else if(state==='square-wait'){
    release();if(stateAge()>140){send('right',true);send('jump',true);mark('square-exit');}
  }else if(state==='square-exit'){
    send('right',true);send('jump',stateAge()<100);
    if(stateAge()>500&&pl.y>=363&&pl.y<=369){
      release();capture('button-cleared');mark('wait');
    }
  }else if(state==='wait'){
    release();if(stateAge()>150){capture('stable-button-clear');stop=true;}
  }
}
if(!pl&&stateAge()>1500){release();capture('death-or-transition');stop=true;}
