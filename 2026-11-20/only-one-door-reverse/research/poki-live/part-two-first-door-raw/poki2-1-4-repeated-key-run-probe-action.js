if(state==='start'){send('right',true);mark('ready');}
if(state==='ready'&&count>=arrivalFrame+3){release();mark('prepare');}
if(state==='prepare'&&pl&&pl.w<30&&pl.y>350){capture('initial');send('right',true);mark('direct-run');}
if(state==='direct-run'&&count%8===0){send('right',false);send('right',true);}
if(state==='direct-run'&&pl&&pl.w>60){release();capture('collision');mark('death');stop=true;}
if(state==='direct-run'&&!pl){release();capture('player-disappeared');mark(lastSeen&&lastSeen.x>690?'transition':'death');if(state==='death')stop=true;}
if(state==='transition'&&pl&&pl.w<30&&pl.x<200){capture('fifth-stage');mark('successor');stop=true;}
