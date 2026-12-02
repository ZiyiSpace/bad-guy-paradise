if(state==='start'){
  window.dispatchEvent(new KeyboardEvent('keydown',{key:'r',code:'KeyR',keyCode:82,which:82,bubbles:true}));mark('retry');
}
if(state==='retry'&&stateAge()>100){
  window.dispatchEvent(new KeyboardEvent('keyup',{key:'r',code:'KeyR',keyCode:82,which:82,bubbles:true}));mark('ready');
}
if(state==='ready'&&stateAge()>650){capture('initial');send('right',true);mark('first-cross');}
if(state==='first-cross'&&pl&&pl.x>=324){send('right',false);send('left',true);capture('second-trigger-edge');mark('back-second');}
if(state==='back-second'&&pl&&pl.x<300){release();mark('wait-second');}
if(state==='wait-second'&&stateAge()>3000){send('right',true);capture('second-underpass');mark('second-takeoff-approach');}
if(state==='second-takeoff-approach'&&pl&&pl.x>=299){send('jump',true);mark('jump-second');}
if(state==='jump-second'&&stateAge()>200){send('jump',false);mark('second-cross');}
if(state==='second-cross'&&pl&&pl.x>400){capture('second-cleared');mark('third-approach');}
if(state==='third-approach'&&pl&&pl.x>=531){capture('third-rising-takeoff');send('jump',true);mark('jump-third');}
if(state==='jump-third'&&stateAge()>450){send('jump',false);mark('third-cross');}
if(state==='third-cross'&&pl&&pl.x>625){release();capture('third-cleared');mark('settle-third');}
if(state==='settle-third'&&stateAge()>500){send('right',true);mark('fourth-approach');}
if(state==='fourth-approach'&&pl&&pl.x>=660){send('jump',true);capture('fourth-before');mark('jump-fourth-first');}
if(state==='jump-fourth-first'&&stateAge()>200){send('jump',false);mark('fourth-middle');}
if(state==='fourth-middle'&&pl&&pl.x>=741){send('jump',true);capture('fourth-second-jump');mark('jump-fourth-second');}
if(state==='jump-fourth-second'&&stateAge()>250){send('jump',false);mark('to-door');}
if(state==='to-door'&&pl&&pl.x>790){capture('door-approach');mark('door-contact');}
if(state==='door-contact'&&!pl){release();capture('transition');mark('arrival');}
if(state==='arrival'&&stateAge()>1700){capture('next-room');stop=true;}
if(!['start','retry','ready','failed','arrival'].includes(state)&&pl&&(pl.w>60||pl.h>70)){release();capture('particles');mark('failed');}
if(state==='failed'&&stateAge()>800)stop=true;
