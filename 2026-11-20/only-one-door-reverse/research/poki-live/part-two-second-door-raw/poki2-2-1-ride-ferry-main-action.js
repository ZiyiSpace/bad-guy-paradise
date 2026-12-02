if(state==='start'){send('jump',true);mark('ready');}
if(state==='ready'&&count>=arrivalFrame+5){release();mark('prepare');}
if(state==='prepare'&&pl&&pl.w<30&&pl.y===330){capture('initial');send('right',true);mark('edge');}
if(state==='edge'&&pl&&pl.x>=222){send('jump',true);capture('board-jump');mark('boarding');}
if(state==='boarding'&&pl&&pl.x>=282){send('right',false);}
if(state==='boarding'&&stateAge()>250){send('jump',false);mark('ride');}
const ferry=platforms.find(p=>p.y===360&&p.h===36&&p.x>=174&&p.x<780);
if(state==='ride'&&pl&&ferry){
 steer(ferry.x+ferry.w/2-6);
 if(ferry.x>=642){capture('ferry-near-right');send('left',false);send('right',true);mark('ferry-edge');}
}
if(state==='ferry-edge'&&pl&&ferry&&pl.x>=ferry.x+ferry.w-42){send('jump',true);capture('exit-jump');mark('exit');}
if(state==='exit'&&stateAge()>250)send('jump',false);
if(!['start','ready','prepare','transition'].includes(state)){
 if(pl&&pl.w>65){release();capture('collision');mark('death');stop=true;}
 if(!pl&&lastSeen){release();capture('player-disappeared');mark(lastSeen.x>790?'transition':'death');if(state==='death')stop=true;}
}
if(state==='transition'&&stateAge()>4200){capture('successor');mark('successor-observe');stop=true;}
