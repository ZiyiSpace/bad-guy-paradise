if(state==='start'&&pl)mark('run-1');
send('right',true);
if(state.startsWith('run-')){
 const index=Number(state.slice(4)),threshold=[418,542,642,766][index-1];
 if(pl&&pl.w<=20&&pl.x>=threshold){mark('jump-'+index);send('jump',true);}
}
if(state.startsWith('jump-')){
 const index=Number(state.slice(5)),age=count-arrivalFrame;
 if(age>13)send('jump',false);
 if(age>18){mark(index<4?'run-'+(index+1):'right-side');}
}
if(state==='right-side'&&pl&&pl.x>825){release();mark('return-ready');stop=true;}
if((missing===3||pl&&pl.w>35)&&count>25&&lastSeen){release();mark('failed');stop=true;}
