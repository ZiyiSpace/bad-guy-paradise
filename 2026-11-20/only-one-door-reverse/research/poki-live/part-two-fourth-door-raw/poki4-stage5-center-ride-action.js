if(state==='start'){send('retry',true);mark('prepare');}
if(state==='prepare'&&stateAge()>100){send('retry',false);mark('ready');}
if(state==='ready'&&pl&&pl.w<30&&pl.h<45&&stateAge()>800){capture('initial');send('right',true);mark('trigger');}
if(state==='trigger'&&pl&&pl.w<30&&pl.x>=120){release();capture('stop-walking');mark('ride');}
if(state==='ride'&&pl&&pl.w<30&&pl.h<45&&pl.x>=651){capture('before-lower-right-gear');send('right',true);send('jump',true);mark('hop');}
if(state==='hop'&&stateAge()>470){release();capture('after-hop');mark('center-ride');}
if(state==='center-ride'&&pl&&pl.w<30&&pl.h<45){
  const board=coloredObjects.filter(q=>q.w>80&&q.area>2000).sort((a,b)=>b.area-a.area)[0];
  if(board){if(count%12===0){send('left',false);send('right',false);}steer(board.x+board.w/2-6);}
  if(pl.y<300&&stateAge()>4000){release();capture('upper-right-arrival');mark('upper-observe');}
}
if(state==='upper-observe'&&stateAge()>1200){capture('stable-upper-right');stop=true;}
if(['ride','hop','center-ride'].includes(state)&&pl&&pl.w>90&&pl.h>60){release();mark('death-animation');capture('death-animation');}
if(state==='death-animation'&&stateAge()>1400){capture('stable-failure');stop=true;}
