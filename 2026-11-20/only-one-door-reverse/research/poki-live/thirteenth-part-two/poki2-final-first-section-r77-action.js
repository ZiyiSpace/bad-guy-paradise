if(state==='start'){release();capture('entry');mark('run-button');}
if(pl&&pl.w<=45&&pl.h>=18&&pl.h<=45){
  const wall=rowMasks.find(r=>r.y===108)?.ranges.find(r=>r[0]>400&&r[1]-r[0]>=66&&r[1]-r[0]<=78);
  const edge=wall?wall[0]:786;
  const roof=rowMasks.find(r=>r.y===108)?.ranges.find(r=>r[1]-r[0]>=30&&r[1]-r[0]<=42);
  if(state==='run-button'){
    send('right',pl.x<356);send('left',false);
    if(pl.x>=350){release();send('right',true);send('jump',true);mark('jump-button');}
  }else if(state==='jump-button'){
    send('right',pl.x<402);send('left',pl.x>411);
    send('jump',stateAge()<120);
    if(stateAge()>750){release();capture('button-result');mark('stairs');}
  }else if(state==='stairs'){
    steer(edge-24);
    if(pl.x>=edge-44){release();mark('climb');}
  }else if(state==='climb'){
    steer(edge-24);send('jump',count%14<2);
    if(pl.y<=112){release();capture('stairs-top');mark('roof-edge');}
  }else if(state==='roof-edge'){
    send('left',true);send('right',false);
    if(pl.x<=edge-104){release();send('left',true);send('jump',true);mark('roof-jump');}
  }else if(state==='roof-jump'){
    send('jump',stateAge()<120);
    send('left',!!roof&&pl.x>roof[1]+2);
    if(roof&&pl.x<=roof[1]+4){
      release();capture('roof-switch');send('right',true);mark('roof-fall');
    }
  }else if(state==='roof-fall'){
    send('right',true);send('left',false);
    if(pl.y>=363&&pl.y<=369&&stateAge()>800){
      release();capture('roof-land');mark('gap-run');
    }
  }else if(state==='gap-run'){
    send('right',true);send('left',false);
    const under=rowMasks.find(r=>r.y===396)?.ranges.find(r=>r[0]<=pl.x+6&&r[1]>pl.x+6);
    if(under&&under[1]<900&&pl.x>=under[1]-36){
      send('jump',true);capture('gap-takeoff');mark('gap-jump');
    }
  }else if(state==='gap-jump'){
    send('right',true);send('jump',stateAge()<180);
    if(stateAge()>550&&pl.y>=363&&pl.y<=369){
      release();capture('gap-land');mark('land-wait');
    }
  }else if(state==='land-wait'){
    release();if(stateAge()>150){capture('stable-land');stop=true;}
  }
}
if(!pl&&stateAge()>1500){release();capture('death-or-transition');stop=true;}
