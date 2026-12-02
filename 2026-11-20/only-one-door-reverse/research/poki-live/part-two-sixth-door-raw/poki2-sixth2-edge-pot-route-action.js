const actor=pl&&pl.w<=24&&pl.h>=18&&pl.h<=36;
const first=coloredObjects.find(q=>q.x>=750&&q.x<=780&&q.h>=27&&q.h<=42);
const middle=coloredObjects.find(q=>q.x>=534&&q.x<=564&&q.h>=27&&q.h<=42);
if(state==='start'){capture('before-retry');send('retry',true);mark('reset');}
else if(state==='reset'&&count-arrivalFrame>=5){release();mark('settle');}
else if(state==='settle'&&actor&&stateAge()>400){capture('initial');send('left',true);mark('approach-first');}
else if(state==='approach-first'&&actor&&pl.x<=810){release();capture('first-pots-trigger');mark('first-pot-wait');}
else if(state==='first-pot-wait'&&actor&&first&&first.y>=315){send('left',true);send('jump',true);capture('first-pot-hop');mark('first-hop');}
else if(state==='first-hop'&&actor&&pl.x<=765){release();mark('first-land');}
else if(state==='first-land'&&actor&&pl.y>=291&&pl.y<=303&&stateAge()>550){capture('first-pot-standing');send('left',true);send('jump',true);mark('first-stair-hop');}
else if(state==='first-stair-hop'&&actor&&pl.x<=714){release();capture('first-stair');mark('first-stair-settle');}
else if(state==='first-stair-settle'&&stateAge()>300){send('left',true);mark('approach-gap');}
else if(state==='approach-gap'&&actor&&pl.x<=612){release();capture('pit-edge');mark('gap-pot-wait');}
else if(state==='gap-pot-wait'&&actor&&middle&&middle.y>=204){capture('jump-before-homing-pot');send('left',true);send('jump',true);mark('gap-hop');}
else if(state==='gap-hop'&&actor&&pl.x<=546){release();capture('above-middle-pot');mark('middle-land');}
else if(state==='middle-land'&&actor&&middle&&stateAge()>70&&pl.y+30>=middle.y-6&&pl.y+30<=middle.y+9){capture('middle-pot-standing');send('left',true);send('jump',true);mark('gap-exit-hop');}
else if(state==='gap-exit-hop'&&actor&&pl.x<=474){release();capture('pit-crossed');mark('crossed-wait');}
else if(state==='crossed-wait'&&stateAge()>1200){capture('after-pit');stop=true;}
