if(state==='start'){
  window.dispatchEvent(new KeyboardEvent('keydown',{key:'r',code:'KeyR',keyCode:82,which:82,bubbles:true}));mark('retry');
}
if(state==='retry'&&stateAge()>100){
  window.dispatchEvent(new KeyboardEvent('keyup',{key:'r',code:'KeyR',keyCode:82,which:82,bubbles:true}));mark('ready');
}
if(state==='ready'&&stateAge()>650){capture('initial');send('right',true);mark('walk');}
if(state==='walk'&&pl&&pl.x>180){capture('first-pillar');mark('pillars');}
if(state==='pillars'&&pl&&(pl.w>60||pl.h>70)){release();capture('particles');mark('failed');}
if(state==='pillars'&&pl&&pl.x>790){capture('door-approach');mark('door-contact');}
if(state==='door-contact'&&!pl){release();capture('door-transition');mark('arrival');}
if(state==='arrival'&&stateAge()>1800){capture('next-room');stop=true;}
if(state==='failed'&&stateAge()>800)stop=true;
