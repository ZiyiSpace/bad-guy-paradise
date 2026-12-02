if(state==='start'){capture('initial');mark('drop-left');}
if(state==='drop-left'){
 send('left',true);
 if(pl&&pl.x<=180){release();mark('settle');capture('left-drop');}
}
if(state==='settle'&&stateAge()>650){mark('upper-run-0');capture('upper-start');}
const upper=[{from:222,to:303},{from:366,to:447},{from:510,to:591},{from:654,to:735}];
for(let i=0;i<upper.length;i++){
 if(state==='upper-run-'+i){
  send('right',true);
  if(pl&&pl.x>=upper[i].from){send('jump',true);mark('upper-hop-'+i);capture(state);}
 }
 if(state==='upper-hop-'+i){
  steer(upper[i].to);
  if(stateAge()>170)send('jump',false);
  if(pl&&pl.w<=27&&Math.abs(pl.x-upper[i].to)<9&&pl.y>=219&&stateAge()>500){
   release();mark(i===3?'upper-end':'upper-run-'+(i+1));capture('upper-land-'+i);
  }
 }
}
if(state==='upper-end'){
 send('right',true);
 if(pl&&pl.x>=756){release();mark('right-drop');capture(state);}
}
if(state==='right-drop'&&stateAge()>800){mark('lower-start');capture('lower-stable');}
if(state==='lower-start'){
 send('left',true);
 if(pl&&pl.x<=660){release();mark('lower-prepare-0');}
}
const lower=[588,516,444,372,300];
for(let i=0;i<lower.length;i++){
 if(state==='lower-prepare-'+i&&stateAge()>150){
  send('jump',true);mark('lower-hop-'+i);capture(state);
 }
 if(state==='lower-hop-'+i){
  steer(lower[i]);
  if(stateAge()>170)send('jump',false);
  if(pl&&pl.w<=27&&Math.abs(pl.x-lower[i])<9&&pl.y>=363&&stateAge()>500){
   release();mark(i===4?'exit':'lower-prepare-'+(i+1));capture('lower-land-'+i);
  }
 }
}
if(state==='exit')send('left',true);
if(progress[1]){release();mark('successor');capture(state);stop=true;}
if(pl&&pl.w>60){release();mark('death-particles');capture(state);stop=true;}
