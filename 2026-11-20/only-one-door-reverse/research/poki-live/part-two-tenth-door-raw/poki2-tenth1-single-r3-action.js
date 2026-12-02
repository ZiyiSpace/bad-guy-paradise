if(state==='start'){
  if(options.skipRetry){capture('continuation-entry');send('left',true);mark('run-left');}
  else{send('retry',true);mark('reset');}
}
if(state==='reset'&&stateAge()>160){send('retry',false);mark('ready');}
if(state==='ready'&&stateAge()>1600&&(!pl||pl.w>40)){
  send('retry',true);mark('reset');
}
if(state==='ready'&&stateAge()>500&&pl&&pl.x<120&&pl.y>=321){
  capture('reset-entry');send('right',true);mark('run-right');
}
if(state==='run-right'&&pl&&pl.w<40&&pl.x>=774&&door&&door.x>870){
  send('right',false);send('left',true);capture('door-flee');mark('run-left');
}
if(state.startsWith('run-')&&pl&&pl.w<40){
  const goingLeft=state==='run-left';
  const row=rowMasks.find(r=>r.y===321);
  const gaps=row?.ranges.slice(0,-1).map((r,i)=>[r[1],row.ranges[i+1][0]])||[];
  const gap=gaps.find(g=>goingLeft?pl.x>g[1]&&pl.x-g[1]<16:g[0]>pl.x&&g[0]-pl.x<16);
  if(gap&&pl.y<=330&&pl.y>=321){send('jump',true);capture('jump-'+gap[0]);mark(goingLeft?'jump-left':'jump-right');}
}
if(state.startsWith('jump-')&&stateAge()>150){send('jump',false);mark(state==='jump-left'?'air-left':'air-right');}
if(state.startsWith('air-')&&stateAge()>180&&pl&&pl.w<40&&pl.y<=330&&pl.y>=321){mark(state==='air-left'?'run-left':'run-right');}
if(progress[1]){release();mark('next-room');capture(state);stop=true;}
if(!['reset','ready','start'].includes(state)&&pl&&pl.w<40&&pl.y<30){
  release();mark('fell-up');capture(state);stop=true;
}
if(!stop&&['run-right','run-left','jump-left','jump-right','air-left','air-right'].includes(state)){
  for(const name of ['left','right'])if(held.has(name)){held.delete(name);send(name,true);}
}
