const actor=pl&&pl.w<=27&&pl.h>=18&&pl.h<=36;
const bands=[324,396].map(y=>{
 const runs=[];
 for(let i=22;i<274;){
  if(!terrain(i,y/3)){i++;continue;}
  const first=i;while(i<274&&terrain(i,y/3))i++;
  runs.push([first*3,(i-first)*3]);
 }
 return {y,runs};
});
records.at(-1).floorBands=bands;
if(state==='start'){
 release();capture('fourth-stable');
 if(!actor||pl.y<289||pl.y>304){mark('unexpected-initial');stop=true;}
 else {send('right',true);mark('to-fourth-hole');}
}
else if(state==='to-fourth-hole'&&actor&&pl.x>=798){release();capture('fourth-hole');mark('fourth-drop');}
else if(state==='fourth-drop'&&actor&&pl.y>=327){send('left',true);capture('fourth-dropping');mark('to-fifth-cover');}
else if(state==='to-fifth-cover'&&actor&&pl.x<=588){release();capture('fifth-right-cover');mark('fifth-wait');}
else if(state==='fifth-wait'&&stateAge()>7500){capture('fifth-cleared');send('left',true);mark('to-door');}
else if(state==='to-door'){
 if(door&&door.x<175&&!options.retreat){options.retreat=true;capture('door-retreat');}
 if(actor&&pl.x<=114){release();capture('door-contact');mark('exit-wait');}
 else if(!actor){release();capture('exit-transition');mark('exit-wait');}
}
else if(state==='exit-wait'&&stateAge()>4000){capture('successor-result');stop=true;}
if(!['start','to-door','exit-wait','death-observe','unexpected-initial'].includes(state)){
 options.missing=actor?0:(options.missing||0)+1;
 if(options.missing>=8){release();capture('lost-actor');mark('death-observe');}
}
else if(state==='death-observe'&&stateAge()>2500){capture('death-stable');stop=true;}
