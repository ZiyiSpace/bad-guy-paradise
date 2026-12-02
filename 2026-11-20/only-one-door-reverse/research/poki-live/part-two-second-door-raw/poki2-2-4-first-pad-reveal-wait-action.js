if(state==='start'){
 window.dispatchEvent(new KeyboardEvent('keydown',{code:'KeyR',key:'r',keyCode:82,which:82,bubbles:true}));mark('ready');
}
if(state==='ready'&&count>=arrivalFrame+5){
 window.dispatchEvent(new KeyboardEvent('keyup',{code:'KeyR',key:'r',keyCode:82,which:82,bubbles:true}));mark('prepare');
}
if(state==='prepare'&&pl&&pl.w<30&&pl.x<160&&pl.y===222){capture('initial');send('right',true);mark('edge');}
if(state==='edge'&&pl&&pl.x>=258){send('jump',true);capture('first-gap-jump');mark('jump-first');}
if(state==='jump-first'&&pl&&pl.x>=324){release();mark('first-land');}
const prev=records.slice(0,-1).findLast(r=>r.player)?.player;
if(state==='first-land'&&pl&&prev&&pl.y===222&&prev.y<=222){capture('first-pad-landed');mark('wait-first');}
if(state==='wait-first'&&count>=arrivalFrame+75){capture('pad-wait-result');stop=true;}
if(!['start','ready','prepare'].includes(state)){
 if(pl&&pl.w>65){release();capture('collision');mark('death');stop=true;}
 if(!pl&&lastSeen){release();capture('player-disappeared');mark('death');stop=true;}
}
