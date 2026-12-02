if(state==='start'){mark(options.resumeExisting?'probe-slow':'upper-run');capture('initial');}
if(state==='upper-run'){
 send('right',true);
 if(pl&&pl.x>=540){release();mark('probe-slow');capture(state);}
}
if(state==='probe-slow'||state==='probe-fast'){
 if(pl){
  if(!held.has('left')&&!held.has('right'))send('right',true);
  if(pl.x>=570){send('right',false);send('left',true);}
  if(pl.x<=516){send('left',false);send('right',true);}
  const recent=records.slice(-5).filter(r=>r.player&&r.player.w<=27);
  let distance=0;for(let i=1;i<recent.length;i++)distance+=Math.abs(recent[i].player.x-recent[i-1].player.x);
  const velocity=recent.length>1?distance/((recent.at(-1).at-recent[0].at)/1000):null;
  if(state==='probe-slow'&&stateAge()>200&&velocity!==null&&velocity<120){mark('probe-fast');capture(state);}
  if(state==='probe-fast'&&velocity>280&&pl.x>=546&&held.has('right')){
   send('left',false);send('right',true);send('jump',true);mark('upper-hop');capture(state);
  }
 }
}
if(state==='upper-hop'){
 steer(750);
 if(count-arrivalFrame>=12)send('jump',false);
 if(pl&&pl.x>=741&&pl.y>=75&&stateAge()>500){release();mark('upper-end');capture(state);}
}
if(state==='upper-end'){
 send('right',true);
 if(pl&&pl.x>=852){release();mark('right-drop');capture(state);}
}
if(state==='right-drop'&&stateAge()>900){release();mark('middle-left');capture('first-drop-stable');}
if(state==='middle-left'){
 send('left',true);
 const danger=(rowMasks.find(r=>r.y===213)?.ranges||[])
  .some(([l,r])=>r-l>=24&&r-l<48&&pl&&r>pl.x-177&&l<pl.x-15);
 if(danger&&pl&&pl.y>=183&&pl.w<=27){send('jump',true);mark('middle-hop');capture(state);}
 if(pl&&pl.x<=102){release();mark('left-drop');capture(state);}
}
if(state==='middle-hop'){
 send('left',true);
 if(count-arrivalFrame>=12)send('jump',false);
 if(stateAge()>550){mark('middle-left');}
 if(pl&&pl.x<=102){release();mark('left-drop');capture(state);}
}
if(state==='left-drop'&&stateAge()>900){mark('third-right');capture('second-drop-stable');}
if(state==='third-right'){
 send('right',true);
 const danger=(rowMasks.find(r=>r.y===321)?.ranges||[])
  .some(([l,r])=>r-l>=24&&r-l<48&&pl&&l<pl.x+177&&r>pl.x+27);
 if(danger&&pl&&pl.y>=291&&pl.w<=27){send('jump',true);mark('third-hop');capture(state);}
 if(pl&&pl.x>=852){release();mark('third-drop');capture(state);}
}
if(state==='third-hop'){
 send('right',true);
 if(count-arrivalFrame>=12)send('jump',false);
 if(stateAge()>550)mark('third-right');
 if(pl&&pl.x>=852){release();mark('third-drop');capture(state);}
}
if(state==='third-drop'&&stateAge()>900){mark('bottom-left');capture('bottom-stable');}
if(state==='bottom-left'){
 send('left',true);
 if(pl&&pl.x<=690){release();mark('bottom-probe-slow');}
}
if(state==='bottom-probe-slow'||state==='bottom-probe-fast'){
 if(pl){
  if(!held.has('left')&&!held.has('right'))send('left',true);
  if(pl.x<=642){send('left',false);send('right',true);}
  if(pl.x>=696){send('right',false);send('left',true);}
  const recent=records.slice(-5).filter(r=>r.player&&r.player.w<=27);
  let distance=0;for(let i=1;i<recent.length;i++)distance+=Math.abs(recent[i].player.x-recent[i-1].player.x);
  const velocity=recent.length>1?distance/((recent.at(-1).at-recent[0].at)/1000):null;
  if(state==='bottom-probe-slow'&&stateAge()>200&&velocity!==null&&velocity<120){mark('bottom-probe-fast');capture(state);}
  if(state==='bottom-probe-fast'&&velocity>280){release();mark('bottom-run-up');capture(state);}
 }
}
if(state==='bottom-run-up'){
 send('left',true);
 if(pl&&pl.x<=630){send('jump',true);mark('bottom-hop');capture(state);}
}
if(state==='bottom-hop'){
 steer(414);
 if(count-arrivalFrame>=15)send('jump',false);
 if(pl&&pl.x<=423&&pl.y>=399&&stateAge()>500){release();mark('exit');capture(state);}
}
if(state==='exit')send('left',true);
if(progress[2]&&state!=='start'){release();mark('successor');capture(state);stop=true;}
if(pl&&pl.w>70){release();mark('death-particles');capture(state);stop=true;}
