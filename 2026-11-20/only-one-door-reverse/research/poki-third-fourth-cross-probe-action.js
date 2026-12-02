if(state==='start'){
  release();capture('prep-entry');mark('gap-prep-cross');
}
if(pl&&pl.w<=45&&pl.h>=18&&pl.h<=45){
  if(state==='gap-prep-cross'){
    send('left',false);send('right',true);send('jump',true);
    if(pl.x>=318){capture('crossed-first-star-trigger');mark('gap-prep-return');}
  }else if(state==='gap-prep-return'){
    send('right',false);send('left',true);send('jump',false);
    if(pl.x<=294){release();capture('returned-safe-platform');mark('gap-prep-wait');}
  }else if(state==='gap-prep-wait'){
    release();
    if(stateAge()>4000){capture('cross-probe-end');stop=true;}
  }
}
if(pl&&pl.w>45){release();capture('death-particles');stop=true;}
