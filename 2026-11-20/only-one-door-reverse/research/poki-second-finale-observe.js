if(state==='start'){release();capture('entry-wait');mark('wait');}
if(pl&&pl.w<=45&&pl.h>=18&&pl.h<=45){
  release();capture('finale-entry');mark('entry');stop=true;
}
