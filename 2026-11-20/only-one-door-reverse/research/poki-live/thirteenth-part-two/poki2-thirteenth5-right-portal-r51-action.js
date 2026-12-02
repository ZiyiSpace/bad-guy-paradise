if(state==='start'){capture('fifth-spawn');mark('right-portal');}
if(state==='right-portal'){
  send('right',!!pl);
  if(pl&&(pl.x<500||pl.y<360)){
    release();capture('first-portal-arrival');mark('arrival');stop=true;
  }
}
if(!pl&&stateAge()>6000){release();capture('missing-actor');stop=true;}
