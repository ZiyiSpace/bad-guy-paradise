if(state==='start'){
  options.gapIndex=0;
  window.dispatchEvent(new KeyboardEvent('keydown',{key:'r',code:'KeyR',keyCode:82,which:82,bubbles:true}));mark('retry');
}
if(state==='retry'&&stateAge()>100){
  window.dispatchEvent(new KeyboardEvent('keyup',{key:'r',code:'KeyR',keyCode:82,which:82,bubbles:true}));mark('ready');
}
const edge=[174,318,462,606,750][options.gapIndex];
if(state==='ready'&&stateAge()>650&&pl&&pl.w<30){capture('initial');send('right',true);mark('approach');}
if(state==='approach'&&pl&&pl.x>=edge-18){capture('takeoff-'+options.gapIndex);send('jump',true);mark('jump');}
if(state==='jump'&&pl&&pl.x>edge+48){send('jump',false);capture('gap-cleared-'+options.gapIndex);options.gapIndex++;mark(options.gapIndex===5?'door-approach':'approach');}
if(state==='door-approach'&&pl&&pl.x>=828){release();capture('door-shaft-approach');mark('hold');}
if(state==='hold'&&stateAge()>1300){capture('door-shaft-stable');stop=true;}
if(!['start','retry','ready','failed'].includes(state)&&pl&&(pl.w>60||pl.h>70||pl.y>300)){release();capture('death-observed');mark('failed');}
if(state==='failed'&&stateAge()>750)stop=true;
