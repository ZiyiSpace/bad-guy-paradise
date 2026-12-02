const actor=pl&&pl.w<=27&&pl.h>=18&&pl.h<=36;
const repeat=name=>{held.delete(name);send(name,true);};
if(state==='start'){release();mark('ready');}
else if(state==='ready'&&actor&&stateAge()>700){capture('initial');send('left',true);mark('left-gap');}
else if(state==='left-gap'&&actor&&pl.x<=225){release();mark('gap');}
else if(state==='gap'&&actor){
 steer(222);
 if(pl.y>=396&&pl.x>=213&&pl.x<=237){release();capture('bottom-gap');send('left',true);mark('button-left');}
}
else if(state==='button-left'&&actor&&pl.x<=192){release();capture('left-button');send('right',true);mark('right-race');}
else if(state==='right-race'&&actor&&pl.x>=804){release();capture('right-gap-position');mark('right-gap');}
else if(state==='right-gap'&&actor){
 steer(810);
 if(pl.y>=396&&pl.x>=798&&pl.x<=822){release();capture('right-bottom-gap');send('left',true);mark('button-right');}
}
else if(state==='button-right'&&actor&&pl.x<=765){release();capture('right-button');send('left',true);mark('left-to630');}
else if(state==='left-to630'&&actor&&pl.x<=633){release();capture('630-position');mark('630-drop');}
else if(state==='630-drop'&&actor){
 steer(630);
 if(pl.y>=396){release();capture('630-ground');send('left',true);mark('left-to519');}
}
else if(state==='left-to519'&&actor&&pl.x<=519){
 send('jump',true);capture('center-pad-short-jump');mark('left-to222');
}
else if(state==='left-to222'&&actor&&pl.x<=225){release();capture('222-position');mark('third-gap');}
else if(state==='third-gap'&&actor){
 steer(222);
 if(pl.y>=396&&pl.x>=213&&pl.x<=237){release();send('left',true);mark('third-button');}
}
else if(state==='third-button'&&actor&&pl.x<=192){release();capture('third-button-contact');send('right',true);mark('third-escape');}
else if(state==='third-escape'&&actor&&pl.x>=477){release();capture('door-approach');mark('door-watch');}
else if(state==='door-watch'&&stateAge()>1400){capture('door-result');stop=true;}
if(state==='left-to222'&&stateAge()>180)send('jump',false);
if(['left-gap','button-left','button-right','left-to630','left-to519','left-to222','third-button'].includes(state))repeat('left');
if(['right-race','third-escape'].includes(state))repeat('right');
if(!actor&&!['ready','door-watch'].includes(state)){options.missing=(options.missing||0)+1;}else options.missing=0;
if(options.missing>35){release();capture('lost-actor');stop=true;}
