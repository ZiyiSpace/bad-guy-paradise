if(state==='start'&&pl)mark('return-run-1');
if(state.startsWith('return-run-')){
 send('left',true);
 const index=Number(state.slice(11)),threshold=index===1?633:522;
 if(pl&&pl.w<=20&&pl.x<=threshold){mark('return-jump-'+index);send('jump',true);}
}
if(state.startsWith('return-jump-')){
 send('left',true);
 const index=Number(state.slice(12)),age=count-arrivalFrame;
 if(age>12)send('jump',false);
 if(age>17)mark(index===1?'return-run-2':'return-door');
}
if(state==='return-door'){
 send('left',true);
 if(pl&&pl.x<245){release();mark('exit-wait');}
}
if(state==='exit-wait'&&count-arrivalFrame>35){release();mark('stage-two-recovered');stop=true;}
if((pl&&pl.w>35)&&count>25&&lastSeen){release();mark('failed');stop=true;}
