if(count===1)mark('wait-final');
if(state==='wait-final'&&stateAge()>180){mark('out-111');send('jump',true);send('left',true);}
if(state.startsWith('out-')||state.startsWith('back-')){
 const target=Number(state.split('-')[1]),age=count-arrivalFrame;
 if(state.startsWith('back-')){send('right',!!pl&&pl.x<target-8);send('left',false);}
 else{send('left',!!pl&&pl.x>target+8);send('right',false);}
 if(stateAge()>450)send('jump',false);
 if(pl&&pl.x>=target-9&&pl.x<=target+22&&pl.y>=295&&pl.y<321&&pl.h>=24&&pl.h<=29&&stateAge()>250){
  const returning=state.startsWith('back-');release();mark((returning?'return-land-':'final-land-')+target);
 }
}
if(state==='final-land-111'&&stateAge()>120){mark('back-183');send('jump',true);send('right',true);}
if(state.startsWith('return-land-')&&stateAge()>120){
 const previous=Number(state.slice(12));
 if(previous<543){mark('back-'+(previous+72));send('jump',true);send('right',true);}
 else{mark('last-hop-to-ground');send('jump',true);send('right',true);}
}
if(state==='last-hop-to-ground'){
 send('right',true);
 if(stateAge()>450)send('jump',false);
 if(pl&&pl.x>635&&pl.y>=327&&pl.h===29){mark('ground-return');}
}
if(state==='ground-return'){
 send('right',true);
 if(pl&&pl.x>784){release();mark('exit-reached');}
}
if(progress[2]&&state!=='successor-visible'){release();mark('successor-visible');}
if(state==='successor-visible'&&stateAge()>200){mark('successor');stop=true;}
if(state==='exit-reached'&&stateAge()>1400&&!progress[2]){release();mark('exit-result');stop=true;}
if((missing===3||pl&&pl.w>35)&&count>25&&lastSeen&&!state.includes('exit')){release();mark('failed');stop=true;}
