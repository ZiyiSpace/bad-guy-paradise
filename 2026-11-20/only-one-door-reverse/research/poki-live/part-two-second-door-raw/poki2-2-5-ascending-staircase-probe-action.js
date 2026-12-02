if(state==='start'){capture('continued-first-step');send('right',true);mark('walk-step');}
const prev=records.slice(0,-1).findLast(r=>r.player)?.player;
if(state==='walk-step'&&pl){
 const next=platforms.find(p=>p.h>=36&&p.x>pl.x&&p.x<824&&p.y<pl.y+30&&p.y>=pl.y-45);
 if(next&&pl.x>=next.x-30){send('jump',true);capture('jump-stair-'+next.x+'-'+next.y);mark('stair-jump-'+next.y);}
 if(pl.x>=775){send('right',true);mark('to-door');}
}
if(state.startsWith('stair-jump-')){
 if(count>=arrivalFrame+3)send('jump',false);
 const top=Number(state.split('-').at(-1));
 if(count>arrivalFrame+6&&pl&&prev&&pl.y>=prev.y&&pl.y===top-30){capture('land-stair-'+top);mark('walk-step');}
}
if(!['start','transition'].includes(state)){
 if(pl&&pl.w>65){release();capture('collision');mark('death');stop=true;}
 if(!pl&&lastSeen){release();capture('player-disappeared');mark(lastSeen.x>750?'transition':'death');if(state==='death')stop=true;}
}
if(state==='transition'&&stateAge()>4000){capture('successor');mark('successor-observe');stop=true;}
