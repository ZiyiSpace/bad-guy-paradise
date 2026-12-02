if(count===1)mark('wait-roof');
if(state==='wait-roof'&&count>8){mark('hop-471');send('jump',true);}
if(state.startsWith('hop-')){
 const target=Number(state.slice(4)),age=count-arrivalFrame;
 if(age>3)steer(target);
 if(age>13)send('jump',false);
 if(pl&&Math.abs(pl.x-target)<10&&pl.y===295&&pl.h===29&&age>18){release();mark('land-'+target);}
}
if(/^land-\d+$/.test(state)&&count-arrivalFrame>8){
 const previous=Number(state.slice(5));
 if(previous>183){mark('hop-'+(previous-72));send('jump',true);}
 else{mark('penultimate-roof');stop=true;}
}
if(missing===2&&count>25&&lastSeen){release();mark('missing-player');stop=true;}
