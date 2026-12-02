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
if(state==='door-approach'&&pl&&pl.x>=840){send('jump',true);capture('shaft-takeoff');mark('shaft-jump');}
if(state==='shaft-jump'&&pl&&pl.x>=855){release();capture('shaft-release');mark('shaft-fall');}
if(state==='shaft-fall'&&pl&&pl.y>180&&pl.w<30){capture('shaft-descending');mark('descend');}
if(['shaft-fall','descend'].includes(state)&&progress[4]){release();capture('fifth-hud');mark('arrival');}
if(state==='arrival'&&stateAge()>1300){capture('next-room-stable');stop=true;}
if(!['start','retry','ready','arrival','failed'].includes(state)&&pl&&(pl.w>60||pl.h>70)){release();capture('particles');mark('failed');}
if(state==='failed'&&stateAge()>1300){capture('after-particles');stop=true;}
