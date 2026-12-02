if(count===1)mark('wait-roof');
if(state==='wait-roof'&&count>8){mark('hop-471');send('jump',true);}
if(state.startsWith('hop-')){
 const target=Number(state.slice(4));
 if(count-arrivalFrame>3)steer(target);
 if(count-arrivalFrame===3)images.push({state:'jump-start-'+target,png:copy.toDataURL('image/png')});
 if(count-arrivalFrame>13)send('jump',false);
 if(pl&&Math.abs(pl.x-target)<8&&pl.y>=293&&pl.y<300&&count-arrivalFrame>18){release();mark('land-'+target);}
}
if(/^land-\d+$/.test(state)&&count-arrivalFrame>7){
 const previous=Number(state.slice(5));
 if(previous>183){mark('hop-'+(previous-72));send('jump',true);}
 else{mark('penultimate-roof');stop=true;}
}
if(missing===2&&count>25&&lastSeen){release();mark('missing-player');stop=true;}
