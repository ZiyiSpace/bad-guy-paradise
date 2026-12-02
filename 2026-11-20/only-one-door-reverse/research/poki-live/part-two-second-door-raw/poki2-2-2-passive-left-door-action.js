if(state==='start'){capture('passenger-initial');mark('ride-to-left');}
if(state==='ride-to-left'&&pl&&pl.x<180){capture('near-left-exit');}
if(state==='ride-to-left'&&!pl&&lastSeen&&lastSeen.x<145){capture('entered-left-exit');mark('transition');}
if(state==='ride-to-left'&&pl&&pl.w>65){capture('collision');mark('death');stop=true;}
if(state==='transition'&&stateAge()>5000){capture('successor');mark('successor-observe');stop=true;}
