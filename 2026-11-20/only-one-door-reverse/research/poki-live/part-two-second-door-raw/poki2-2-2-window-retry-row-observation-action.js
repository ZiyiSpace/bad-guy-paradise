if(state==='start'){
 window.dispatchEvent(new KeyboardEvent('keydown',{code:'KeyR',key:'r',keyCode:82,which:82,bubbles:true}));
 capture('before-retry');mark('ready');
}
if(state==='ready'&&count>=arrivalFrame+5){
 window.dispatchEvent(new KeyboardEvent('keyup',{code:'KeyR',key:'r',keyCode:82,which:82,bubbles:true}));mark('prepare');
}
if(state==='prepare'&&pl&&pl.w<30&&pl.x>800&&pl.y===330){capture('restored-second-stage');send('left',true);mark('one-step');}
if(state==='one-step'&&count>=arrivalFrame+2){release();mark('observe-row');}
if(state==='observe-row'&&stateAge()>4500){capture('row-after-wait');stop=true;}
