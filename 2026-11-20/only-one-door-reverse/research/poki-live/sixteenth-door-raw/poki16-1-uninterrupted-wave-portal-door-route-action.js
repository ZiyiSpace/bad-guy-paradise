if(state==='start'){capture('initial');send('right',true);mark('run');}
if(state==='run'&&door&&door.x<100){release();send('left',true);mark('return-left');capture('door-changed');}
if(state==='run'&&pl&&pl.x>890){release();mark('exit-transition');capture('exit-transition');}
if(state==='return-left'&&pl&&pl.x<=128){send('up',true);mark('left-pit-jump');capture('left-pit-jump');}
if(state==='left-pit-jump'&&pl&&pl.x<62){release();mark('exit-transition');capture('exit-transition');}
if(state==='exit-transition'&&stateAge()>1800){capture('next-stage-initial');stop=true;}
