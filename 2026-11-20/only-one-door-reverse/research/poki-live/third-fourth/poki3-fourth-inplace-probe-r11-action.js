if(state==='start'){
  release();capture('inplace-entry');mark('gap-inplace-probe');
}
if(state==='gap-inplace-probe'){
  send('left',false);send('right',false);send('jump',stateAge()<300);
  if(stateAge()>4000){release();capture('inplace-probe-end');stop=true;}
}
if(pl&&pl.w>45){release();capture('death-particles');stop=true;}
