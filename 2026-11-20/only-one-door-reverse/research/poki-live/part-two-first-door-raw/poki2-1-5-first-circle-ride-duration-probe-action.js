if(state==='start'){capture('initial');mark('ride-observe');}
if(state==='ride-observe'&&pl&&pl.w<30)steer(303);
if(state==='ride-observe'&&stateAge()>5000){release();capture('ride-end');mark('ride-observed');stop=true;}
if(state==='ride-observe'&&pl&&pl.w>65){release();capture('collision');mark('death');stop=true;}
if(state==='ride-observe'&&!pl){release();capture('player-disappeared');mark('death');stop=true;}
