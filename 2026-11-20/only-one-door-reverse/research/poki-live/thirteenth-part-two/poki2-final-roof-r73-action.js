if(state==='start'){release();capture('entry');mark('roof-edge');}
if(pl&&pl.w<=45&&pl.h>=18&&pl.h<=45){
  const wall=rowMasks.find(r=>r.y===108)?.ranges.find(r=>r[0]>400&&r[1]-r[0]>=66&&r[1]-r[0]<=78);
  const edge=wall?wall[0]:786;
  const roof=rowMasks.find(r=>r.y===108)?.ranges.find(r=>r[1]-r[0]>=30&&r[1]-r[0]<=42);
  if(state==='roof-edge'){
    send('left',true);send('right',false);
    if(pl.x<=edge-104){release();send('left',true);send('jump',true);mark('roof-jump');}
  }else if(state==='roof-jump'){
    if(stateAge()>120)send('jump',false);
    send('left',!!roof&&pl.x>roof[1]+2);
    if(pl.y>140){release();capture('roof-result');mark('roof-fall');}
  }else if(state==='roof-fall'){
    release();
    if(pl.y>=360){capture('roof-land');stop=true;}
  }
}
if(!pl&&stateAge()>1500){release();capture('death-or-transition');stop=true;}
