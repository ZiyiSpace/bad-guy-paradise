if(state==='start'){capture('initial');send('right',true);mark('walking-off-left');}
if(state==='walking-off-left'&&pl&&pl.x>=465){release();capture('center-platform-descent');mark('center-wait');}
if(state==='center-wait'&&stateAge()>5500){capture('platform-wait-result');stop=true;}
if(!['start','transition'].includes(state)){
 if(pl&&pl.w>65){release();capture('collision');mark('death');stop=true;}
 if(!pl&&lastSeen){release();capture('player-disappeared');mark('death');stop=true;}
}
