if(state==='start'){release();capture('entry');mark('forward');}
if(pl&&pl.w<=45&&pl.h>=18&&pl.h<=45){
  if(state==='forward'){
    send('right',true);
    const button=rowMasks.find(r=>r.y===384)?.ranges.find(r=>
      r[1]-r[0]>=9&&r[1]-r[0]<=30&&r[0]>pl.x+40);
    if(button){release();capture('next-mechanic');mark('wait');}
    if(stateAge()>5000){release();capture('forward-limit');mark('wait');}
  }else if(state==='wait'){
    release();if(stateAge()>150){capture('stable-next');stop=true;}
  }
}
if(!pl&&stateAge()>1500){release();capture('death-or-transition');stop=true;}
