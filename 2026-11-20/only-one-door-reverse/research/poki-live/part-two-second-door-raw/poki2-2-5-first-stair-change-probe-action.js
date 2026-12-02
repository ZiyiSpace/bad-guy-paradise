if(state==='start'){capture('initial');send('right',true);mark('first-edge');}
if(state==='first-edge'&&pl&&pl.x>=252){send('jump',true);capture('first-step-jump');mark('first-jump');}
if(state==='first-jump'&&count>=arrivalFrame+3)send('jump',false);
if(state==='first-jump'&&pl&&pl.x>=312){release();mark('first-land');}
const prev=records.slice(0,-1).findLast(r=>r.player)?.player;
if(state==='first-land'&&pl&&prev&&pl.y>=prev.y&&pl.y<=402&&count>arrivalFrame+4){capture('landed');mark('first-wait');}
if(state==='first-wait'&&count>=arrivalFrame+75){capture('wait-result');stop=true;}
if(!['start','transition'].includes(state)){
 if(pl&&pl.w>65){release();capture('collision');mark('death');stop=true;}
 if(!pl&&lastSeen){release();capture('player-disappeared');mark('death');stop=true;}
}
