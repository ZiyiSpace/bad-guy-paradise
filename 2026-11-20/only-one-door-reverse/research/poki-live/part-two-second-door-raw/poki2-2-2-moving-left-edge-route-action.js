if(state==='start'){send('jump',true);mark('ready');}
if(state==='ready'&&count>=arrivalFrame+5){release();mark('prepare');}
if(state==='prepare'&&pl&&pl.w<30&&pl.x>800&&pl.y>=330&&pl.y<=336){capture('initial');send('left',true);mark('walking');}
const under=pl&&platforms.find(p=>p.y===360&&p.h===36&&pl.x+pl.w>p.x&&pl.x<p.x+p.w);
if(state==='walking'&&pl&&under&&pl.y>=324&&pl.y<=336&&pl.x-under.x<=42){
 send('jump',true);capture('jump-at-moving-left-edge-'+count);mark('jumping');
}
if(state==='jumping'&&stateAge()>240){send('jump',false);mark('walking');}
if(!['start','ready','prepare','transition'].includes(state)){
 if(pl&&pl.w>65){release();capture('collision');mark('death');stop=true;}
 if(!pl&&lastSeen){release();capture('player-disappeared');mark(lastSeen.x<145?'transition':'death');if(state==='death')stop=true;}
}
if(state==='transition'&&stateAge()>5000){capture('successor');mark('successor-observe');stop=true;}
