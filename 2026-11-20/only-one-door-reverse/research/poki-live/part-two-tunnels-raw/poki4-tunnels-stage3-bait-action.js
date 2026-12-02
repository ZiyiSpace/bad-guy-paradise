if(state==='start'){
  window.dispatchEvent(new KeyboardEvent('keydown',{key:'r',code:'KeyR',keyCode:82,which:82,bubbles:true}));mark('retry');
}
if(state==='retry'&&stateAge()>100){
  window.dispatchEvent(new KeyboardEvent('keyup',{key:'r',code:'KeyR',keyCode:82,which:82,bubbles:true}));mark('ready');
}
if(state==='ready'&&stateAge()>650&&pl&&pl.w<30){capture('initial');send('left',true);mark('bait-approach');}
if(state==='bait-approach'&&pl&&pl.x<=756){send('jump',true);capture('bait-takeoff');mark('bait');}
if(state==='bait'&&pl&&pl.x<=741){send('left',false);send('right',true);capture('pillar-trigger');mark('retreat');}
if(state==='retreat'&&pl&&pl.x>=777){release();capture('retreated');mark('wait');}
if(state==='wait'&&stateAge()>1000){capture('pillar-returned');send('left',true);mark('cross-approach');}
if(state==='cross-approach'&&pl&&pl.x<=756){send('jump',true);capture('cross-takeoff');mark('cross');}
if(state==='cross'&&pl&&pl.x<660){send('jump',false);capture('first-gap-cleared');mark('next-gap');}
if(state==='next-gap'&&pl&&pl.x<603){release();capture('next-trigger-approach');mark('hold');}
if(state==='hold'&&stateAge()>850){capture('hold-final');stop=true;}
if(!['start','retry','ready','failed'].includes(state)&&pl&&(pl.w>60||pl.h>70)){release();capture('particles');mark('failed');}
if(state==='failed'&&stateAge()>650)stop=true;
