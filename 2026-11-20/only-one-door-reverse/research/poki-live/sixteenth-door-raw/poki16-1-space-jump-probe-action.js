if(state==='start'){send('space',true);mark('ready');}
if(state==='ready'&&stateAge()>250){release();mark('prepare');}
if(state==='prepare'&&pl&&pl.x<120&&pl.y>250&&pl.w<32){capture('initial');send('right',true);mark('run');}
if(state==='run'&&pl&&pl.x>=710){send('space',true);mark('door-jump');capture('door-jump');}
if(state==='door-jump'&&door&&door.x<100){release();send('left',true);mark('return-left');capture('door-changed');}
if(state==='return-left'&&pl&&pl.x<140){send('space',true);mark('left-pit-jump');capture('left-pit-jump');}
if(state==='left-pit-jump'&&pl&&pl.x<65){release();mark('exit-transition');capture('exit-transition');}
if(state==='exit-transition'&&stateAge()>1800){capture('next-stage-initial');stop=true;}
