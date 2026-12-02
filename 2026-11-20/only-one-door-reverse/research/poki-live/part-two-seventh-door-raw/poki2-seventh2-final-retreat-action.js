const actor=pl&&pl.w<=27&&pl.h>=18&&pl.h<=36;
const balls=coloredObjects.filter(q=>q.w>=27&&q.w<=42&&q.h>=18&&q.h<=36&&q.y>=288);
const repeat=name=>{held.delete(name);send(name,true);};
if(state==='start'){release();options.presses=0;mark('ready');}
else if(state==='ready'&&actor&&stateAge()>800){capture('initial');send('left',true);mark('upper-left');}
else if(state==='upper-left'&&actor&&pl.x<=498){release();mark('lower-drop');}
else if(state==='lower-drop'&&actor&&pl.y>=291){send('left',true);mark('button-approach');}
else if(state==='button-approach'&&actor&&pl.x<=309){send('jump',true);mark('button-jump');}
else if(state==='button-jump'&&actor&&pl.x<=264){send('left',false);mark('button-land');}
else if(state==='button-land'&&actor&&pl.y>=294&&stateAge()>500){release();options.presses++;capture('pressed-'+options.presses);mark('shot-wait');}
else if(state==='shot-wait'&&actor&&balls.some(q=>q.x>pl.x-105&&q.x<pl.x)){send('jump',true);send('left',true);capture('shot-jump-'+options.presses);mark('shot-hop');}
else if(state==='shot-hop'&&actor&&(pl.x<=189||stateAge()>380)){release();capture('shot-crossed-'+options.presses);mark('shot-clear-wait');}
else if(state==='shot-clear-wait'&&actor&&stateAge()>3600){capture('wall-after-'+options.presses);if(options.presses>=4){send('right',true);mark('exit-approach');}else{send('right',true);send('jump',true);mark('return-button');}}
else if(state==='return-button'&&actor&&pl.x>=252){send('right',false);mark('button-land');}
else if(state==='exit-approach'&&actor&&pl.x>=207){send('jump',true);capture('skip-button');mark('exit-run');}
else if(state==='exit-run'&&actor&&pl.x>=678){release();capture('final-proximity-trigger');send('left',true);mark('final-retreat');}
else if(state==='exit-run'&&stateAge()>500){send('jump',false);}
else if(state==='final-retreat'&&actor&&pl.x<=486){release();capture('final-safe-left');mark('final-shot-wait');}
else if(state==='final-shot-wait'&&actor&&balls.some(q=>q.x>pl.x-105&&q.x<pl.x)){send('jump',true);send('left',true);capture('final-shot-jump');mark('final-shot-hop');}
else if(state==='final-shot-hop'&&actor&&(pl.x<=420||stateAge()>380)){release();send('right',true);capture('final-shot-crossed');mark('final-exit');}
else if(state==='final-exit'&&stateAge()>500){send('jump',false);}
if(['upper-left','button-approach','button-jump','shot-hop','final-retreat','final-shot-hop'].includes(state))repeat('left');
if(['return-button','exit-approach','exit-run','final-exit'].includes(state))repeat('right');
if(progress[2]){release();if(state!=='successor'){capture('third-progress-observed');mark('successor');}else if(stateAge()>2000){capture('independent-successor');stop=true;}}
if(state==='ready'&&stateAge()>3500&&!actor){capture('no-actor');stop=true;}
