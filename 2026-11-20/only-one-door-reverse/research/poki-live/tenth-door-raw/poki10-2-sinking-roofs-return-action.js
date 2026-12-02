if(count===1)mark('inspect-return');
if(state==='inspect-return'&&count>8){
 if(pl&&pl.w<=20&&pl.x<145&&pl.y<323){mark('back-183');send('jump',true);}
 else{mark('need-restart');stop=true;}
}
if(state.startsWith('back-')){
 const target=Number(state.slice(5)),age=count-arrivalFrame;
 if(age>3)steer(target);
 if(age>13)send('jump',false);
 if(age>19&&pl&&pl.w<=20&&Math.abs(pl.x-target)<10&&pl.y>285){
  release();mark('return-land-'+target);
 }
}
if(state.startsWith('return-land-')&&count-arrivalFrame>6){
 const previous=Number(state.slice(12));
 if(previous<615){mark('back-'+(previous+72));send('jump',true);}
 else{mark('ground-return');send('right',true);}
}
if(state==='ground-return'){
 send('right',true);
 if(pl&&pl.x>780)mark('exit-reached');
}
if(state==='exit-reached'){send('right',true);if(count-arrivalFrame>28){release();mark('successor');stop=true;}}
if(missing===2&&count>25&&lastSeen){release();mark('missing-player');stop=true;}
