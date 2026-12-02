if(state==='start'){send('retry',true);mark('ready');}
if(state==='ready'&&count>=arrivalFrame+3){release();mark('prepare');}
if(state==='prepare'&&pl&&pl.w<30&&pl.y>390){capture('initial');send('right',true);mark('direct-run');}
if(state==='direct-run'&&floorGaps.length){capture('floor-opening');}
if(state==='direct-run'&&pl&&pl.w>60){release();capture('collision');mark('death');stop=true;}
if(state==='direct-run'&&!pl){release();capture('player-disappeared');mark('death');stop=true;}
