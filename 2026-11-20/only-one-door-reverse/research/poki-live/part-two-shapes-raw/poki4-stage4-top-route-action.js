if(state==='start'){
  window.dispatchEvent(new KeyboardEvent('keydown',{key:'r',code:'KeyR',keyCode:82,which:82,bubbles:true}));mark('retry');
}
if(state==='retry'&&stateAge()>100){
  window.dispatchEvent(new KeyboardEvent('keyup',{key:'r',code:'KeyR',keyCode:82,which:82,bubbles:true}));mark('ready');
}
if(state==='ready'&&stateAge()>750){capture('stable-original-initial');send('right',true);mark('push-first');}
if(state==='push-first'&&pl&&pl.x>=300){send('jump',true);capture('first-gap-hop');mark('first-hop');}
if(state==='first-hop'&&stateAge()>180){send('jump',false);mark('push-second');}
if(state==='push-second'&&pl&&pl.x>=480){send('jump',true);capture('second-gap-hop');mark('second-hop');}
if(state==='second-hop'&&stateAge()>180){send('jump',false);mark('push-third');}
if(state==='push-third'&&pl&&pl.x>=660){send('jump',true);capture('third-gap-hop');mark('third-hop');}
if(state==='third-hop'&&stateAge()>180){send('jump',false);mark('right-ledge');}
if(state==='right-ledge'&&pl&&pl.x>=864){release();capture('above-right-door');mark('drop-right');}
if(state==='drop-right'&&pl&&pl.y>=360){send('left',true);mark('right-door-approach');}
if(state==='right-door-approach'&&pl&&pl.x<=834){release();capture('right-door-response');mark('door-settle');}
if(progress[4]&&state!=='success'){release();capture('five-hud-marks');mark('success');}
if(state==='success'&&stateAge()>950){capture('stable-next-room');stop=true;}
if(pl&&pl.y>490&&!['ready','retry','success'].includes(state)){release();capture('fell');stop=true;}
