const actor=pl&&pl.w<=27&&pl.h>=18&&pl.h<=36;
const bands=[36,108,180,252,324,396].map(y=>{
 const runs=[];
 for(let i=46;i<274;){
  if(!terrain(i,y/3)){i++;continue;}
  const first=i;while(i<274&&terrain(i,y/3))i++;
  runs.push([first*3,(i-first)*3]);
 }
 return {y,runs};
});
records.at(-1).floorBands=bands;
if(state==='start'){release();send('retry',true);mark('reset');}
else if(state==='reset'&&stateAge()>90){send('retry',false);mark('ready');}
else if(state==='ready'&&actor&&pl.y===78&&stateAge()>450){capture('initial');send('right',true);mark('to-first-cover');}
else if(state==='to-first-cover'&&actor&&pl.x>=486){release();capture('first-cover');mark('first-wait');}
else if(state==='first-wait'&&stateAge()>6500){capture('first-cleared');send('left',true);mark('to-first-hole');}
else if(state==='to-first-hole'&&actor&&pl.x<=150){release();capture('first-hole');mark('first-drop');}
else if(state==='first-drop'&&actor&&pl.y>=111){send('right',true);capture('first-dropping');mark('to-second-cover');}
else if(state==='to-second-cover'&&actor&&pl.x>=474){release();capture('second-cover');mark('second-wait');}
else if(state==='second-wait'&&stateAge()>6500){capture('second-cleared');send('right',true);mark('to-second-hole');}
else if(state==='to-second-hole'&&actor&&pl.x>=798){release();capture('second-hole');mark('second-drop');}
else if(state==='second-drop'&&actor&&pl.y>=183){send('left',true);capture('second-dropping');mark('to-third-cover');}
else if(state==='to-third-cover'&&actor&&pl.x<=372){release();capture('third-cover');mark('third-wait');}
else if(state==='third-wait'&&stateAge()>6500){capture('third-cleared');send('left',true);mark('to-third-hole');}
else if(state==='to-third-hole'&&actor&&pl.x<=150){release();capture('third-hole');mark('third-drop');}
else if(state==='third-drop'&&actor&&pl.y>=255){send('right',true);capture('third-dropping');mark('to-fourth-cover');}
else if(state==='to-fourth-cover'&&actor&&pl.x>=486){send('right',false);send('left',true);capture('fourth-trigger');mark('return-fourth-cover');}
else if(state==='return-fourth-cover'&&actor&&pl.x<=372){release();capture('fourth-left-cover');mark('fourth-wait');}
else if(state==='fourth-wait'&&stateAge()>7500){capture('fourth-cleared');stop=true;}
if(!['start','reset','ready','death-observe'].includes(state)){
 options.missing=actor?0:(options.missing||0)+1;
 if(options.missing>=8){release();capture('lost-actor');mark('death-observe');}
}
else if(state==='death-observe'&&stateAge()>2500){capture('death-stable');stop=true;}
