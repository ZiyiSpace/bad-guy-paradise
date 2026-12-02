if(state==='start'){capture('initial');send('right',true);mark('direct-right');}
if(state==='direct-right'&&pl&&pl.x>=260&&pl.x<285){capture('edge-approach');}
if(state==='direct-right'&&pl&&pl.w>65){release();capture('collision');mark('death');stop=true;}
if(state==='direct-right'&&!pl&&lastSeen){release();capture('player-disappeared');mark(lastSeen.x>780?'transition':'death');if(state==='death')stop=true;}
if(state==='transition'&&stateAge()>2600){capture('successor');stop=true;}
