const actor=pl&&pl.w<=24&&pl.h>=18&&pl.h<=36;
const pots=coloredObjects.filter(o=>o.w>=21&&o.w<=30&&o.h>=30&&o.h<=36&&o.y<290);
const rowY=pots.length>=7?Math.min(...pots.map(o=>o.y)):null;
const roller=coloredObjects.find(o=>o.y>=288&&o.y<=300&&o.w>=24&&o.w<=39&&o.h>=21&&o.h<=30);
if(actor&&state==='exit'&&pl.x>850)options.exitNear=true;
if(!['start','reset','ready','success-watch'].includes(state)&&!options.exitNear){
 options.missingActor=actor?0:(options.missingActor||0)+1;
 if(options.missingActor>4){release();capture('route-death');stop=true;}
}
if(!stop&&state==='start'){release();send('retry',true);mark('reset');}
else if(!stop&&state==='reset'&&count-arrivalFrame>=5&&stateAge()>150){send('retry',false);mark('ready');}
else if(!stop&&state==='ready'&&actor&&stateAge()>600){capture('initial');mark('gap-one');}
else if(!stop&&state==='gap-one'){steer(354);if(actor&&Math.abs(pl.x-354)<9){release();capture('first-gap');mark('wait-one');}}
else if(!stop&&state==='wait-one'&&rowY!==null&&rowY>=260){capture('first-low');mark('break-one');}
else if(!stop&&state==='break-one'&&rowY===null){capture('first-break');mark('settle-one');}
else if(!stop&&state==='settle-one'&&stateAge()>600){mark('gap-two');}
else if(!stop&&state==='gap-two'){steer(390);if(actor&&Math.abs(pl.x-390)<9){release();capture('second-gap');mark('wait-two');}}
else if(!stop&&state==='wait-two'&&rowY!==null&&rowY>=260){capture('second-low');mark('break-two');}
else if(!stop&&state==='break-two'&&rowY===null){capture('second-break');mark('settle-two');}
else if(!stop&&state==='settle-two'&&stateAge()>600){mark('gap-three');}
else if(!stop&&state==='gap-three'){steer(534);if(actor&&Math.abs(pl.x-534)<9){release();capture('third-gap');mark('wait-three');}}
else if(!stop&&state==='wait-three'&&rowY!==null&&rowY>=260){capture('third-low');mark('break-three');}
else if(!stop&&state==='break-three'&&rowY===null){capture('third-break');mark('settle-three');}
else if(!stop&&state==='settle-three'&&stateAge()>600){mark('gap-four');}
else if(!stop&&state==='gap-four'){steer(642);if(actor&&Math.abs(pl.x-642)<9){release();capture('fourth-gap');mark('wait-four');}}
else if(!stop&&state==='wait-four'&&rowY!==null&&rowY>=260){capture('fourth-low');mark('break-four');}
else if(!stop&&state==='break-four'&&rowY===null){capture('fourth-break');mark('settle-four');}
else if(!stop&&state==='settle-four'&&actor&&roller&&roller.x<pl.x+90&&roller.x>pl.x+36){
 capture('roller-approach');send('jump',true);send('right',true);mark('jump-roller');
}
else if(!stop&&state==='jump-roller'&&stateAge()>260){send('jump',false);capture('roller-jump');mark('exit');}
else if(!stop&&state==='exit'&&progress[3]){release();capture('next-progress');mark('success-watch');}
else if(!stop&&state==='success-watch'&&actor&&stateAge()>900){capture('next-stable');stop=true;}
