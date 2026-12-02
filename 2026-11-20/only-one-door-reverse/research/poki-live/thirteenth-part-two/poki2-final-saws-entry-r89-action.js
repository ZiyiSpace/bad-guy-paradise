if(state==='start'){release();capture('entry');mark('forward');}
if(pl&&pl.w<=45&&pl.h>=18&&pl.h<=45){
  if(state==='forward'){
    send('right',true);
    const button=rowMasks.find(r=>r.y===384)?.ranges.find(r=>
      r[1]-r[0]>=9&&r[1]-r[0]<=30&&r[0]>pl.x+40);
    const circle=rowMasks.filter(r=>[180,216,252,324].includes(r.y)).some(r=>
      r.ranges.some(v=>v[1]-v[0]>=48&&v[1]-v[0]<=78&&v[0]>180&&v[0]<800));
    if(button||circle){release();capture('next-mechanic');mark('wait');}
    if(stateAge()>5000){release();capture('forward-limit');mark('wait');}
  }else if(state==='wait'){
    release();if(stateAge()>150){capture('stable-next');stop=true;}
  }
}
if(!pl&&stateAge()>1500){release();capture('death-or-transition');stop=true;}
