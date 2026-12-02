if(state==='start'){
  window.dispatchEvent(new KeyboardEvent('keydown',{key:'r',code:'KeyR',keyCode:82,which:82,bubbles:true}));mark('retry');
}
if(state==='retry'&&stateAge()>100){
  window.dispatchEvent(new KeyboardEvent('keyup',{key:'r',code:'KeyR',keyCode:82,which:82,bubbles:true}));mark('ready');
}
if(state==='ready'&&stateAge()>650){capture('initial');send('left',true);mark('approach');}
if(state==='approach'&&pl&&pl.x<=756){capture('takeoff');send('jump',true);mark('jump-one');}
if(state==='jump-one'&&stateAge()>650){send('jump',false);}
if(state==='jump-one'&&pl&&pl.x<687){send('left',false);capture('pillar-arrival');mark('hold');}
if(state==='hold'&&stateAge()>650){send('jump',false);}
if(state==='hold'&&stateAge()>1000){capture('pillar-settled');stop=true;}
if(!['start','retry','ready','failed'].includes(state)&&pl&&(pl.w>60||pl.h>70)){release();capture('particles');mark('failed');}
if(state==='failed'&&stateAge()>650)stop=true;
