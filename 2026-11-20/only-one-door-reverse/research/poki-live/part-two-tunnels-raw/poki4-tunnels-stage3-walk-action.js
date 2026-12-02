if(state==='start'){
  window.dispatchEvent(new KeyboardEvent('keydown',{key:'r',code:'KeyR',keyCode:82,which:82,bubbles:true}));mark('retry');
}
if(state==='retry'&&stateAge()>100){
  window.dispatchEvent(new KeyboardEvent('keyup',{key:'r',code:'KeyR',keyCode:82,which:82,bubbles:true}));mark('ready');
}
if(state==='ready'&&stateAge()>650){capture('initial');send('left',true);mark('walk-left');}
if(state==='walk-left'&&pl&&pl.x<780){capture('first-gap');mark('through-pads');}
if(!['start','retry','ready','failed','arrival'].includes(state)&&pl&&(pl.w>60||pl.h>70)){release();capture('particles');mark('failed');}
if(state==='through-pads'&&pl&&pl.x<90){capture('door-approach');mark('door-contact');}
if(state==='door-contact'&&!pl){release();capture('transition');mark('arrival');}
if(state==='arrival'&&stateAge()>1900){capture('next-room');stop=true;}
if(state==='failed'&&stateAge()>800)stop=true;
