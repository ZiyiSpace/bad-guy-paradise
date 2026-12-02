if(state==='start'){
  window.dispatchEvent(new KeyboardEvent('keydown',{key:'r',code:'KeyR',keyCode:82,which:82,bubbles:true}));mark('retry');
}
if(state==='retry'&&stateAge()>100){
  window.dispatchEvent(new KeyboardEvent('keyup',{key:'r',code:'KeyR',keyCode:82,which:82,bubbles:true}));mark('ready');
}
if(state==='ready'&&stateAge()>700){capture('stable-tunnel-initial');send('left',true);mark('walk-left');}
if(state==='walk-left'&&pl&&pl.x<600){capture('upper-pit-approach');mark('pit-response');}
if(state==='pit-response'&&pl&&(pl.w>50||pl.h>65)){release();capture('walk-left-particles');mark('outcome');}
if(state==='outcome'&&stateAge()>1200){capture('stable-walk-outcome');stop=true;}
