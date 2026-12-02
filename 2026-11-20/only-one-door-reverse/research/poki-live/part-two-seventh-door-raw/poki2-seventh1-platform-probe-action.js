if(state==='start'){release();mark('ready');}
else if(state==='ready'&&stateAge()>1200&&pl&&pl.w<30&&pl.x<70){capture('initial');send('right',true);mark('approach');}
else if(state==='approach'&&pl&&pl.x>=156){send('jump',true);mark('jump-platform');}
else if(state==='jump-platform'&&pl&&pl.x>=198){send('right',false);mark('land-platform');}
else if(state==='land-platform'&&stateAge()>700){release();capture('platform-result');mark('observe');}
else if(state==='observe'&&stateAge()>2000){capture('platform-stable');stop=true;}
