if(state==='start'){
 window.dispatchEvent(new KeyboardEvent('keydown',{code:'KeyR',key:'r',keyCode:82,which:82,bubbles:true}));
 mark('ready');
}
if(state==='ready'&&count>=arrivalFrame+5){
 window.dispatchEvent(new KeyboardEvent('keyup',{code:'KeyR',key:'r',keyCode:82,which:82,bubbles:true}));mark('prepare');
}
if(state==='prepare'&&pl&&pl.w<30&&pl.x>800&&pl.y===330){capture('initial');send('left',true);mark('start-row');}
if(state==='start-row'&&count>=arrivalFrame+2){release();mark('passenger');}
if(state==='passenger'&&pl&&pl.x<=360){capture('near-row-reversal');mark('wait-reversal');}
const previous=records.slice(0,-1).findLast(r=>r.player)?.player;
if(state==='wait-reversal'&&pl&&previous&&pl.x>previous.x){capture('row-moving-right');send('left',true);send('jump',true);mark('jumping');}
const under=pl&&platforms.find(p=>p.y===360&&p.h===36&&pl.x+pl.w>p.x&&pl.x<p.x+p.w);
if(state==='walking'&&pl&&under&&pl.y>=324&&pl.y<=336&&pl.x-under.x<=42){
 send('jump',true);capture('jump-at-returning-left-edge-'+count);mark('jumping');
}
if(state==='jumping'&&stateAge()>240){send('jump',false);mark('walking');}
if(!['start','ready','prepare','transition'].includes(state)){
 if(pl&&pl.w>65){release();capture('collision');mark('death');stop=true;}
 if(!pl&&lastSeen){release();capture('player-disappeared');mark(lastSeen.x<145?'transition':'death');if(state==='death')stop=true;}
}
if(state==='transition'&&stateAge()>5000){capture('successor');mark('successor-observe');stop=true;}
