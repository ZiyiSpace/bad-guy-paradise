const actor=pl&&pl.w<=27&&pl.h>=18&&pl.h<=36;
const bands=[108,180,252,324,396].map(y=>{
 const gaps=[];
 for(let i=46;i<274;){
  if(terrain(i,y/3)){i++;continue;}
  const first=i;while(i<274&&!terrain(i,y/3))i++;
  gaps.push([first*3,(i-first)*3]);
 }
 return {y,gaps};
});
records.at(-1).floorBands=bands;
if(state==='start'){release();capture('first-cover-stable');send('left',true);mark('to-hole');}
else if(state==='to-hole'&&actor&&pl.x<=150){release();capture('first-hole-position');mark('drop');}
else if(state==='drop'&&actor&&pl.y>=111){send('right',true);capture('first-drop');mark('to-second-center');}
else if(state==='to-second-center'&&actor&&pl.x>=474){release();capture('second-cover');mark('second-wait');}
else if(state==='second-wait'&&stateAge()>6500){capture('second-result');stop=true;}
if(!['start','death-observe'].includes(state)){
 options.missing=actor?0:(options.missing||0)+1;
 if(options.missing>=8){release();capture('lost-actor');mark('death-observe');}
}
else if(state==='death-observe'&&stateAge()>2500){capture('death-stable');stop=true;}
