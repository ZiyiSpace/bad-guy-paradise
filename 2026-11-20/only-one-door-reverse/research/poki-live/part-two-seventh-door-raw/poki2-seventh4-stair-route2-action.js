const actor=pl&&pl.w<=27&&pl.h>=18&&pl.h<=36;
const repeat=name=>{held.delete(name);send(name,true);};
const leap=(next)=>{release();send('jump',true);send('left',true);capture(next+'-jump');mark(next);};
if(state==='start'){release();mark('ready');}
else if(state==='ready'&&actor&&stateAge()>700){capture('initial');send('right',true);mark('right');}
else if(state==='right'&&actor&&pl.x>=876&&pl.y<=171){release();capture('upper-right-turn');send('left',true);mark('upper-left');}
else if(state==='upper-left'&&actor&&pl.x<=750){leap('to-high-right');}
else if(state==='to-high-right'&&actor&&pl.x<=660){release();capture('high-right-position');mark('high-right-land');}
else if(state==='high-right-land'&&actor&&pl.y>=75&&pl.y<=84&&stateAge()>450){send('left',true);mark('high-right-edge');}
else if(state==='high-right-edge'&&actor&&pl.x<=618){leap('to-middle-high');}
else if(state==='to-middle-high'&&actor&&pl.x<=477){release();capture('middle-high-position');mark('middle-high-land');}
else if(state==='middle-high-land'&&actor&&pl.y>=219&&pl.y<=225&&stateAge()>150){send('left',true);capture('lower-middle-landed');mark('middle-edge');}
else if(state==='middle-edge'&&actor&&pl.x<=405){release();send('jump',true);capture('stair-216-jump');mark('stair-216');}
else if(state==='stair-216'&&actor&&pl.y>=183&&pl.y<=189&&stateAge()>550){release();send('jump',true);capture('stair-180-jump');mark('stair-180');}
else if(state==='stair-180'&&actor&&pl.y>=147&&pl.y<=153&&stateAge()>550){release();send('jump',true);capture('stair-144-jump');mark('stair-144');}
else if(state==='stair-144'&&actor&&pl.y>=111&&pl.y<=117&&stateAge()>550){release();send('jump',true);send('right',true);capture('stair-108-jump');mark('stair-108');}
else if(state==='stair-108'&&actor&&pl.x>=435){send('right',false);mark('stair-108-land');}
else if(state==='stair-108-land'&&actor&&pl.y>=75&&pl.y<=81&&stateAge()>400){leap('to-high-left');}
else if(state==='to-high-left'&&actor&&pl.x<=360){release();capture('high-left-position');mark('high-left-land');}
else if(state==='high-left-land'&&actor&&pl.y>=39&&pl.y<=48&&stateAge()>450){send('left',true);mark('high-left-edge');}
else if(state==='high-left-edge'&&actor&&pl.x<=327){leap('to-left-pad');}
else if(state==='to-left-pad'&&actor&&pl.x<=225){release();capture('left-pad-position');mark('left-pad-land');}
else if(state==='left-pad-land'&&actor&&pl.y>=111&&pl.y<=120&&stateAge()>450){send('left',true);mark('left-pad-edge');}
else if(state==='left-pad-edge'&&actor&&pl.x<=183){leap('to-door');}
else if(state==='to-door'&&actor&&pl.x<=120){release();capture('door-position');mark('door-land');}
if(['right','stair-108'].includes(state))repeat('right');
if(['upper-left','high-right-edge','to-high-right','to-middle-high','middle-edge','high-left-edge','left-pad-edge','to-high-left','to-left-pad','to-door'].includes(state))repeat('left');
if(held.has('jump')&&stateAge()>180)send('jump',false);
if(progress[4]){release();if(state!=='successor'){capture('fifth-progress');mark('successor');}else if(stateAge()>1800){capture('independent-successor');stop=true;}}
if(!actor&&state!=='ready'&&state!=='successor'){options.missing=(options.missing||0)+1;}else options.missing=0;
if(options.missing>30){release();capture('lost-actor');stop=true;}
