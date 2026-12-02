const actor=pl&&pl.w<=30&&pl.h<=36;
if(state==='start'){capture('fifth-spawn');mark('approach');}
if(actor){
  if(state==='approach'){
    send('right',true);
    if(pl.x>=810){capture('before-square-jump');mark('jump');}
  }else if(state==='jump'){
    send('right',pl.x<861);send('jump',stateAge()<140);
    if(pl.x>=861){send('jump',false);capture('above-square');mark('land');}
  }else if(state==='land'){
    steer(867);
    if(pl.x<600||pl.y<300){release();capture('jump-destination');mark('arrival');stop=true;}
    if(stateAge()>1800){release();capture('landing-result');stop=true;}
  }
}else if(stateAge()>1800){
  release();capture('missing-or-transition');stop=true;
}
