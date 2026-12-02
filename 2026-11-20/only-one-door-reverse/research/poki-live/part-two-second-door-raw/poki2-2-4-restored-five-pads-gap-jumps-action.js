if(state==='start'){capture('continued-first-pad');mark('wait-reveal');}
const pads=platforms.filter(p=>p.y===252&&p.h===36&&p.x>=300&&p.x<643&&p.w>=33);
const prev=records.slice(0,-1).findLast(r=>r.player)?.player;
if(state==='wait-reveal'&&pads.length>=5){capture('five-pads-restored');mark('next-gap');}
if(state==='next-gap'&&count>arrivalFrame&&pl){
 const next=platforms.find(p=>p.y===252&&p.h>0&&p.x>pl.x+pl.w+12&&p.x<750);
 if(next){capture('jump-to-'+next.x);send('right',true);send('jump',true);mark('pad-jump-'+next.x);}
 else{send('right',true);mark('to-door');}
}
if(state.startsWith('pad-jump-')){
 const target=Number(state.split('-').at(-1));
 if(count>=arrivalFrame+3)send('jump',false);
 if(pl&&pl.x>=target){send('right',false);}
 if(count>arrivalFrame+8&&pl&&prev&&pl.y===222&&prev.y<=222){release();capture('land-on-pad-'+target);mark('next-gap');}
}
if(!['start','transition'].includes(state)){
 if(pl&&pl.w>65){release();capture('collision');mark('death');stop=true;}
 if(!pl&&lastSeen){release();capture('player-disappeared');mark(lastSeen.x>745?'transition':'death');if(state==='death')stop=true;}
}
if(state==='transition'&&stateAge()>4000){capture('successor');mark('successor-observe');stop=true;}
