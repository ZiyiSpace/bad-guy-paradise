const actor=pl&&pl.w<=27&&pl.h>=18&&pl.h<=36;
const repeat=name=>{held.delete(name);send(name,true);};
if(state==='start'){release();mark('ready');}
else if(state==='ready'&&actor&&pl.y<=72&&stateAge()>800){capture('initial');send('left',true);mark('first-left');}
else if(state==='first-left'&&actor&&pl.x<=216){release();capture('first-gap');mark('first-drop');}
else if(state==='first-drop'&&actor&&pl.y>=108){send('right',true);capture('second-corridor');mark('second-right');}
else if(state==='second-right'&&actor&&pl.x>=714){release();capture('second-gap');mark('second-drop');}
else if(state==='second-drop'&&actor&&pl.y>=180){release();capture('third-corridor');mark('third-wait');}
else if(state==='third-wait'&&stateAge()>1200){send('left',true);mark('third-approach');}
else if(state==='third-approach'&&actor){
 let hole=false;for(let i=238;i<250;i++)if(!terrain(i,72))hole=true;
 if(hole){release();capture('third-gap-moved');send('right',true);mark('third-return');}
}
else if(state==='third-return'&&actor&&pl.x>=678){release();capture('before-third-drop');mark('third-shot-pass');}
else if(state==='third-shot-pass'&&stateAge()>750){send('right',true);mark('third-drop-approach');}
else if(state==='third-drop-approach'&&actor&&pl.x>=717){release();capture('third-right-gap');mark('third-right-drop');}
else if(state==='third-right-drop'&&actor&&pl.y>=252){release();capture('fourth-right-entry');send('left',true);mark('fourth-left');}
else if(state==='fourth-left'&&actor&&pl.x<=216){release();capture('fourth-left-gap');mark('fourth-left-drop');}
else if(state==='fourth-left-drop'&&actor&&pl.y>=324){send('right',true);capture('last-corridor');mark('last-right');}
else if(state==='last-right'&&actor&&pl.x>=432&&(!door||door.x>920||door.x<100)){release();capture('door-relocating');send('left',true);mark('last-left');}
else if(state==='third-left'&&actor&&pl.x<=216){release();capture('third-gap');mark('third-drop');}
else if(state==='third-drop'&&actor&&pl.y>=252){send('right',true);capture('fourth-corridor');mark('fourth-right');}
else if(state==='fourth-right'&&actor&&pl.x>=714){release();capture('fourth-gap');mark('fourth-drop');}
else if(state==='fourth-drop'&&actor&&pl.y>=324){send('right',true);capture('last-corridor');mark('last-right');}
if(['first-left','third-left','third-approach','fourth-left','last-left'].includes(state))repeat('left');
if(['second-right','fourth-right','last-right','third-return','third-drop-approach'].includes(state))repeat('right');
if(progress[3]){release();if(state!=='successor'){capture('fourth-progress-observed');mark('successor');}else if(stateAge()>1800){capture('independent-successor');stop=true;}}
if(state!=='ready'&&state!=='start'&&!actor){options.missing=(options.missing||0)+1;}else options.missing=0;
if(options.missing>45){release();capture('lost-actor');stop=true;}
if(state==='ready'&&stateAge()>3500&&!actor){capture('no-actor');stop=true;}
