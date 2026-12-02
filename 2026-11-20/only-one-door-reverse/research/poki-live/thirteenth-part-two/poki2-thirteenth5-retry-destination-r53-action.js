if(state==='start'){release();capture('portal-transition');mark('arrival-wait');}
if(pl&&pl.w<=30&&pl.h<=36){
  release();capture('portal-destination');mark('arrival');stop=true;
}
