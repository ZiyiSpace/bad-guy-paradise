if(state==='start'){send('retry',true);mark('prepare');}
if(state==='prepare'&&stateAge()>100){send('retry',false);mark('ready');}
if(state==='ready'&&pl&&pl.w<30&&pl.h<45&&stateAge()>800){capture('initial');send('right',true);mark('board-trigger');}
if(state==='board-trigger'&&pl&&pl.w<30&&pl.x>=120){release();capture('stop-walking');mark('ride');}
if(state==='ride'&&pl&&pl.w<30&&pl.h<45&&pl.y>505){release();mark('falling');capture('falling');}
if(state==='falling'&&stateAge()>1400){capture('stable-failure');stop=true;}
if(state==='ride'&&stateAge()>18000){release();capture('ride-final');stop=true;}
