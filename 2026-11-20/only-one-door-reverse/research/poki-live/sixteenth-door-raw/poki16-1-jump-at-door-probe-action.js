if(state==='start'){send('jump',true);mark('ready');}
if(state==='ready'&&stateAge()>250){release();mark('prepare');}
if(state==='prepare'&&pl&&pl.x<120&&pl.y>250&&pl.w<32){capture('initial');send('right',true);mark('run');}
if(state==='run'&&pl&&pl.x>=750){send('jump',true);mark('door-jump');capture('door-jump');}
if(state==='door-jump'&&pl&&pl.x>850){release();mark('exit-transition');capture('exit-transition');}
if(state==='exit-transition'&&stateAge()>1800){capture('next-stage-initial');stop=true;}
