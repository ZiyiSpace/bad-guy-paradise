if(state==='start'){release();capture('entry');mark('stairs');}
if(pl&&pl.w<=45&&pl.h>=18&&pl.h<=45){
  const wall=rowMasks.find(r=>r.y===108)?.ranges.find(r=>r[0]>400&&r[1]-r[0]>=66&&r[1]-r[0]<=78);
  const edge=wall?wall[0]:786;
  if(state==='stairs'){
    steer(edge-24);
    if(pl.x>=edge-44){release();mark('climb');}
  }else if(state==='climb'){
    steer(edge-24);
    send('jump',count%14<2);
    if(pl.y<=112){release();capture('stairs-top');mark('top');stop=true;}
  }
}
if(!pl&&stateAge()>1500){release();capture('death-or-transition');stop=true;}
