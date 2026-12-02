if(state==='start'){
 window.dispatchEvent(new KeyboardEvent('keydown',{code:'KeyR',key:'r',keyCode:82,which:82,bubbles:true}));
 mark('ready');
}
if(state==='ready'&&count>=arrivalFrame+5){
 window.dispatchEvent(new KeyboardEvent('keyup',{code:'KeyR',key:'r',keyCode:82,which:82,bubbles:true}));mark('prepare');
}
if(state==='prepare'&&pl&&pl.w<30&&pl.x>800&&pl.y===330){capture('initial');send('left',true);mark('start-row');}
if(state==='start-row'&&count>=arrivalFrame+2){release();mark('passenger');}
if(state==='passenger'&&pl&&pl.x<=210){capture('left-bank-arrival');send('left',true);mark('exit-left');}
if(!['start','ready','prepare','transition'].includes(state)){
 if(pl&&pl.w>65){release();capture('collision');mark('death');stop=true;}
 if(!pl&&lastSeen){release();capture('player-disappeared');mark(lastSeen.x<145?'transition':'death');if(state==='death')stop=true;}
}
if(state==='transition'&&stateAge()>5000){capture('successor');mark('successor-observe');stop=true;}
