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
if(state==='start'){
 release();capture('third-stable');
 if(!actor||pl.y<217||pl.y>232){mark('unexpected-initial');stop=true;}
 else {send('left',true);mark('to-third-hole');}
}
else if(state==='to-third-hole'&&actor&&pl.x<=150){release();capture('third-hole');mark('third-drop');}
else if(state==='third-drop'&&actor&&pl.y>=255){send('right',true);capture('third-dropping');mark('follow-fourth-cover');}
else if(state==='follow-fourth-cover'&&actor){
 const cover=bands.find(b=>b.y===252).runs.find(r=>r[1]>=90&&r[1]<=300);
 const target=cover?cover[0]+cover[1]/2-6:480;
 records.at(-1).coverTarget=target;
 steer(target);
 if(cover&&cover[1]===108&&!options.sawNarrow){options.sawNarrow=true;capture('fourth-narrow-cover');}
 if(stateAge()>9500){release();capture('fourth-result');stop=true;}
}
if(!['start','death-observe','unexpected-initial'].includes(state)){
 options.missing=actor?0:(options.missing||0)+1;
 if(options.missing>=8){release();capture('lost-actor');mark('death-observe');}
}
else if(state==='death-observe'&&stateAge()>2500){capture('death-stable');stop=true;}
