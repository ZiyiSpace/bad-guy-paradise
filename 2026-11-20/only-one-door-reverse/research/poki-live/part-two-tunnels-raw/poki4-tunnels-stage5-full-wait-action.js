if(state==='start'){
 window.dispatchEvent(new KeyboardEvent('keydown',{key:'r',code:'KeyR',keyCode:82,which:82,bubbles:true}));mark('retry');
}
if(state==='retry'&&stateAge()>100){
 window.dispatchEvent(new KeyboardEvent('keyup',{key:'r',code:'KeyR',keyCode:82,which:82,bubbles:true}));mark('ready');
}
if(state==='ready'&&stateAge()>650&&pl&&pl.x<150){capture('initial');send('right',true);mark('walk');}
if(state==='walk'&&pl&&pl.x>290){capture('lift-entered');mark('ride');}
if(state==='ride'&&pl&&pl.y<150){capture('upper-approach');mark('upper');}
if(state==='upper'&&pl&&pl.x>405){capture('top-crossed');mark('top-walk');}
if(['walk','ride','upper','top-walk'].includes(state)&&pl&&(pl.w>60||pl.h>70)){release();capture('particles');mark('failed');}
if(state==='failed'&&stateAge()>1400){capture('after-particles');stop=true;}
if(state==='top-walk'&&stateAge()>2400){release();capture('second-corner');stop=true;}
