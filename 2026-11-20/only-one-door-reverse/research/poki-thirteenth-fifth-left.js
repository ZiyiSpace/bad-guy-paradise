const actor=pl&&pl.w<=30&&pl.h<=36;
if(state==='start'){capture('left-bottom-entry');mark('approach');}
if(actor){
  if(state==='approach'){
    send('left',true);
    if(pl.x<=132){capture('before-left-square');mark('jump');}
  }else if(state==='jump'){
    send('left',pl.x>78);send('jump',stateAge()<140);
    if(pl.x<=78){send('jump',false);capture('above-left-square');mark('land');}
  }else if(state==='land'){
    steer(78);
    if(pl.y<330||pl.x>400){release();capture('second-destination');mark('arrival');stop=true;}
    if(stateAge()>1900){release();capture('landing-result');stop=true;}
  }
}else if(stateAge()>2100){release();capture('missing-or-transition');stop=true;}
