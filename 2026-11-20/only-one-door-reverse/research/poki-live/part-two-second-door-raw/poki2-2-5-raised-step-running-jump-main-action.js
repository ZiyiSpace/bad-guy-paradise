if(state==='start'){
 window.dispatchEvent(new KeyboardEvent('keydown',{code:'KeyR',key:'r',keyCode:82,which:82,bubbles:true}));mark('ready');
}
if(state==='ready'&&count>=arrivalFrame+5){
 window.dispatchEvent(new KeyboardEvent('keyup',{code:'KeyR',key:'r',keyCode:82,which:82,bubbles:true}));mark('prepare');
}
if(state==='prepare'&&pl&&pl.w<30&&pl.x<260&&pl.y===402){capture('initial');send('right',true);mark('walk-step');}
const prev=records.slice(0,-1).findLast(r=>r.player)?.player;
if(state==='walk-step'&&pl){
 const next=platforms.find(p=>p.h>=36&&p.x>pl.x&&p.x<715&&p.y<pl.y+30&&p.y>=pl.y-45);
 if(next&&pl.x>=next.x-30){send('jump',true);capture('jump-stair-'+next.x+'-'+next.y);mark('stair-jump-'+next.y);}
}
if(state.startsWith('stair-jump-')){
 if(count>=arrivalFrame+3)send('jump',false);
 const top=Number(state.split('-').at(-1));
 if(count>arrivalFrame+6&&pl&&prev&&pl.y>=prev.y&&pl.y===top-30){
  capture('land-stair-'+top);mark(top===216?'lure-lift':'walk-step');
 }
}
if(state==='lure-lift'&&pl&&pl.x>=684){release();capture('near-top-step-trigger');mark('lift-wait');}
if(state==='lift-wait'&&pl&&pl.y===114){capture('penultimate-step-raised');send('left',true);mark('lift-retreat');}
if(state==='lift-retreat'&&pl&&pl.x<=672){release();send('right',true);capture('run-up-from-raised-step');mark('lift-edge');}
if(state==='lift-edge'&&pl&&pl.x>=702){send('jump',true);capture('lift-edge-gap-jump');mark('door-jump');}
if(state==='door-jump'&&count>=arrivalFrame+12)send('jump',false);
if(!['start','ready','prepare','transition'].includes(state)){
 if(pl&&pl.w>65){release();capture('collision');mark('death');stop=true;}
 if(!pl&&lastSeen){release();capture('player-disappeared');mark(lastSeen.x>785&&lastSeen.y<150?'transition':'death');if(state==='death')stop=true;}
}
if(state==='transition'&&stateAge()>4000){capture('map-after-door');mark('successor-observe');stop=true;}
