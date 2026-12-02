if(state==='start'){send('right',true);mark('ready');}
if(state==='ready'&&stateAge()>250){release();mark('prepare');}
if(state==='prepare'&&pl&&pl.x<120&&pl.y>250&&pl.w<32){capture('initial');send('up',true);mark('up-held');}
if(state==='up-held'&&count>arrivalFrame+15){release();mark('landing');}
if(state==='landing'&&count>arrivalFrame+12){capture('landed');stop=true;}
