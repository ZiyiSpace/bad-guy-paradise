const actor=pl&&pl.w<=27&&pl.h>=18&&pl.h<=36;
const balls=coloredObjects.filter(q=>q.w>=27&&q.w<=42&&q.h>=18&&q.h<=36);
const repeat=name=>{held.delete(name);send(name,true);};
if(state==='start'){release();mark('ready');}
else if(state==='ready'&&actor&&pl.x<70&&pl.y===222&&stateAge()>1200){capture('initial');send('right',true);mark('first-platform-approach');}
else if(state==='first-platform-approach'&&actor&&pl.x>=156){send('jump',true);mark('first-platform-jump');}
else if(state==='first-platform-jump'&&actor&&pl.x>=198){send('right',false);mark('first-platform-land');}
else if(state==='first-platform-land'&&actor&&pl.y===186&&stateAge()>600){release();capture('safe-platform');send('right',true);mark('burst-approach');}
else if(['burst-approach','burst-hop'].includes(state)&&actor&&pl.x>=595){release();send('left',true);capture('burst-trigger');mark('burst-retreat');}
else if(state==='burst-approach'&&actor&&pl.y>=219&&balls.some(q=>q.x>pl.x+pl.w&&q.x<pl.x+100&&q.y===222)){send('jump',true);capture('upper-shot-jump');mark('burst-hop');}
else if(state==='burst-hop'&&stateAge()>320){send('jump',false);mark('burst-approach');}
else if(state==='burst-retreat'&&actor&&pl.x<=276){send('jump',true);mark('return-platform-jump');}
else if(state==='return-platform-jump'&&actor&&pl.x<=213){send('left',false);mark('return-platform-land');}
else if(state==='return-platform-land'&&actor&&pl.y===186&&stateAge()>600){release();capture('returned-safe-platform');mark('burst-wait');}
else if(state==='burst-wait'&&stateAge()>6000){capture('burst-cleared');send('right',true);mark('gap-approach');}
else if(state==='gap-approach'&&actor&&pl.x>=714){release();capture('gap-entry');mark('gap-drop');}
else if(state==='gap-drop'&&actor&&pl.y>=327){capture('lower-landed');send('left',true);mark('button-approach');}
else if(state==='button-approach'&&actor&&pl.x<=453){send('jump',true);mark('button-jump');}
else if(state==='button-jump'&&actor&&pl.x<=411){send('left',false);mark('button-land');}
else if(state==='button-land'&&actor&&pl.y===330&&stateAge()>500){release();capture('lower-button-pressed');send('right',true);mark('lower-exit-run');}
else if(state==='lower-exit-run'&&actor&&pl.x>=765){send('right',false);capture('exit-wall');mark('lower-shot-wait');}
else if(state==='lower-shot-wait'&&actor&&balls.some(q=>q.y>=327&&q.x<pl.x&&q.x>pl.x-105)){send('left',true);send('jump',true);capture('lower-shot-jump');mark('lower-shot-hop');}
else if(state==='lower-shot-hop'&&actor&&(pl.x<=705||stateAge()>380)){send('left',false);send('right',true);capture('lower-shot-crossed');mark('exit-follow');}
else if(state==='exit-follow'&&stateAge()>500){send('jump',false);}
if(['first-platform-approach','first-platform-jump','burst-approach','burst-hop','gap-approach','lower-exit-run','exit-follow'].includes(state))repeat('right');
if(['burst-retreat','return-platform-jump','button-approach','button-jump','lower-shot-hop'].includes(state))repeat('left');
if(progress[1]){release();if(state!=='successor'){capture('second-progress-observed');mark('successor');}else if(stateAge()>1000){capture('independent-successor');stop=true;}}
if(!['start','ready','dead','successor'].includes(state)){
  options.missing=actor?0:(options.missing||0)+1;
  if(options.missing>=8){release();capture('lost-actor');mark('dead');}
}
if(state==='dead'&&stateAge()>1500){capture('death-stable');stop=true;}
if(state==='ready'&&stateAge()>4000&&!actor){capture('no-actor');stop=true;}
