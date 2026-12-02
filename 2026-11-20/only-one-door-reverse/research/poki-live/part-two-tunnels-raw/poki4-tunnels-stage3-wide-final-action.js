if(state==='start'){
  options.gapIndex=0;
  window.dispatchEvent(new KeyboardEvent('keydown',{key:'r',code:'KeyR',keyCode:82,which:82,bubbles:true}));mark('retry');
}
if(state==='retry'&&stateAge()>100){
  window.dispatchEvent(new KeyboardEvent('keyup',{key:'r',code:'KeyR',keyCode:82,which:82,bubbles:true}));mark('ready');
}
const edge=[750,570,390,210][options.gapIndex];
const crossingEdge=options.gapIndex===3?246:edge;
if(state==='ready'&&stateAge()>650&&pl&&pl.w<30){capture('initial');send('left',true);mark('bait-approach');}
if(state==='bait-approach'&&pl&&pl.x<=edge+6){send('jump',true);capture('bait-takeoff-'+options.gapIndex);mark('bait');}
if(state==='bait'&&pl&&pl.x<=edge-9){send('left',false);send('right',true);capture('pillar-trigger-'+options.gapIndex);mark('retreat');}
if(state==='retreat'&&pl&&pl.x>=edge+27){release();capture('retreated-'+options.gapIndex);mark('wait');}
if(state==='wait'&&stateAge()>450&&platforms.some(p=>p.x<=edge-54&&p.x+p.w>edge-54&&p.y===288)){
  capture('obstacle-settled-'+options.gapIndex);send('left',true);mark('cross-approach');
}
if(state==='cross-approach'&&pl&&pl.x<=crossingEdge+6){send('jump',true);capture('cross-takeoff-'+options.gapIndex);mark('cross');}
if(state==='cross'&&pl&&pl.x<edge-99&&pl.y<300){
  send('jump',false);capture('gap-cleared-'+options.gapIndex);
  options.gapIndex++;mark(options.gapIndex===4?'door-approach':'bait-approach');
}
if(state==='door-approach'&&pl&&pl.x<66&&pl.y<300){capture('door-contact');mark('door-contact');}
if(state==='door-contact'&&progress[3]){release();capture('fourth-hud');mark('arrival');}
if(state==='arrival'&&stateAge()>1200){capture('next-room-stable');stop=true;}
if(!['start','retry','ready','arrival','failed'].includes(state)&&pl&&(pl.w>60||pl.h>70||pl.y>400)){release();capture('death-observed');mark('failed');}
if(state==='failed'&&stateAge()>650)stop=true;
