const actor=pl&&pl.w<=27&&pl.h>=18&&pl.h<=36;
const pots=coloredObjects.filter(o=>o.w>=21&&o.w<=30&&o.h>=30&&o.h<=36);
records.at(-1).potCandidates=pots;
if(state==='start'){release();send('retry',true);mark('reset');}
else if(state==='reset'&&count-arrivalFrame>=5&&stateAge()>150){send('retry',false);mark('ready');}
else if(state==='ready'&&actor&&stateAge()>1200){capture('initial');send('right',true);mark('activate');}
else if(state==='activate'&&actor&&pl.x>=486){release();capture('center-cover');mark('wait-cover');}
else if(state==='wait-cover'&&stateAge()>6500){capture('cover-result');stop=true;}
