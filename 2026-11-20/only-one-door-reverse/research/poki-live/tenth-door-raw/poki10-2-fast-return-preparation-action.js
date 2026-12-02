if(count===1)mark('restart');
if(state==='restart'&&count>8&&pl&&pl.w<25&&pl.x>740){release();mark('approach');}
if(state==='approach'){
 send('left',true);
 if(pl&&pl.x<625){release();mark('ready-roof');}
}
if(state==='ready-roof'&&count-arrivalFrame>8){mark('first-hop');send('jump',true);send('left',true);}
if(state==='first-hop'){
 steer(543);
 if(stateAge()>450)send('jump',false);
 if(pl&&Math.abs(pl.x-543)<20&&pl.y===295&&pl.h===29&&stateAge()>250){release();mark('land-543');}
}
if(/^land-\d+$/.test(state)&&stateAge()>140){
 const previous=Number(state.slice(5));
 if(previous===(options.stopAt||183)){mark('roof-ready-'+previous);stop=true;}
 else if(previous>183){mark('hop-'+(previous-72));send('jump',true);send('left',true);}
 else{mark('penultimate-roof');stop=true;}
}
if(state.startsWith('hop-')){
 const target=Number(state.slice(4)),age=count-arrivalFrame;
 send('left',!!pl&&pl.x>target+8);send('right',false);
 if(stateAge()>450)send('jump',false);
 if(pl&&pl.x>=target-9&&pl.x<=target+22&&pl.y===295&&pl.h>=24&&pl.h<=29&&stateAge()>250){release();mark('land-'+target);}
}
if((missing===3||pl&&pl.w>35)&&count>25&&lastSeen){release();mark('failed');stop=true;}
