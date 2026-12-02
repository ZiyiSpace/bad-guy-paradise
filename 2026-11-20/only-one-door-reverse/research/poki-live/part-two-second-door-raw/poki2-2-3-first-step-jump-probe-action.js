if(state==='start'){
 window.dispatchEvent(new KeyboardEvent('keydown',{code:'KeyR',key:'r',keyCode:82,which:82,bubbles:true}));mark('ready');
}
if(state==='ready'&&count>=arrivalFrame+5){
 window.dispatchEvent(new KeyboardEvent('keyup',{code:'KeyR',key:'r',keyCode:82,which:82,bubbles:true}));mark('prepare');
}
if(state==='prepare'&&pl&&pl.w<30&&pl.x<260&&pl.y===222){capture('initial');send('right',true);mark('drop');}
if(state==='drop'&&pl&&pl.x>=465){release();mark('land-center');}
if(state==='land-center'&&pl&&pl.y===402){send('jump',true);send('right',true);capture('first-step-jump');mark('step-one');}
if(state==='step-one'&&pl&&pl.x>=516){send('right',false);}
if(state==='step-one'&&stateAge()>280){send('jump',false);}
if(state==='step-one'&&pl&&pl.y===366){release();capture('first-step-landed');mark('wait-next-step');}
if(state==='wait-next-step'&&stateAge()>3000){capture('wait-result');stop=true;}
if(!['start','ready','prepare','transition'].includes(state)){
 if(pl&&pl.w>65){release();capture('collision');mark('death');stop=true;}
 if(!pl&&lastSeen){release();capture('player-disappeared');mark('death');stop=true;}
}
