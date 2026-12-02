if(count===1)mark('ready-first');
if(state==='ready-first'&&count>8){mark('first-hop');send('jump',true);send('left',true);}
if(state==='first-hop'){
 steer(543);
 if(count-arrivalFrame>13)send('jump',false);
 if(pl&&Math.abs(pl.x-543)<10&&pl.y===295&&pl.h===29&&count-arrivalFrame>18){release();mark('land-543');}
}
if(/^land-\d+$/.test(state)&&count-arrivalFrame>8){
 const previous=Number(state.slice(5));mark('hop-'+(previous-72));send('jump',true);
}
if(state.startsWith('hop-')){
 const target=Number(state.slice(4));
 if(count-arrivalFrame>3)steer(target);
 if(count-arrivalFrame>13)send('jump',false);
 if(target===111&&count%2===0)images.push({state:'last-'+count,png:copy.toDataURL('image/png')});
 if(pl&&Math.abs(pl.x-target)<10&&pl.y===295&&pl.h===29&&count-arrivalFrame>18){
  release();mark(target===111?'last-roof':'land-'+target);
 }
}
if(state==='last-roof'){
 if(count-arrivalFrame<14&&count%2===0)images.push({state:'on-last-'+count,png:copy.toDataURL('image/png')});
 if(count-arrivalFrame>12){mark('roof-result');stop=true;}
}
if(missing===2&&count>25&&lastSeen){release();mark('missing-player');stop=true;}
