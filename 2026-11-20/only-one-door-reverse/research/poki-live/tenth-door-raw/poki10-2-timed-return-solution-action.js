if(count===1)mark('wait-final');
if(state==='wait-final'&&count>8){mark('out-111');send('jump',true);}
if(state.startsWith('out-')||state.startsWith('back-')){
 const target=Number(state.split('-')[1]),age=count-arrivalFrame;
 if(state.startsWith('back-')){send('right',!!pl&&pl.x<target-3);send('left',false);}
 else if(age>3)steer(target);
 if(age>13)send('jump',false);
 if(state==='out-111'&&age%3===0&&age<36)images.push({state:'last-'+age,png:copy.toDataURL('image/png')});
 if(pl&&Math.abs(pl.x-target)<12&&pl.y>=295&&pl.y<321&&pl.h===29&&age>18){
  const returning=state.startsWith('back-');release();mark((returning?'return-land-':'final-land-')+target);
 }
}
if(state==='final-land-111'&&count-arrivalFrame>7){mark('back-183');send('jump',true);send('right',true);}
if(state.startsWith('return-land-')&&count-arrivalFrame>6){
 const previous=Number(state.slice(12));
 if(previous<615){mark('back-'+(previous+72));send('jump',true);send('right',true);}
 else{mark('ground-return');send('right',true);}
}
if(state==='ground-return'){
 send('right',true);
 if(pl&&pl.x>778)mark('exit-reached');
}
if(state==='exit-reached'&&count-arrivalFrame>28){release();mark('successor');stop=true;}
if((missing===3||pl&&pl.w>35)&&count>25&&lastSeen&&!state.includes('exit')){release();mark('failed');stop=true;}
