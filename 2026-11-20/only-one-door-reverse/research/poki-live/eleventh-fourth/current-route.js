const row=y=>rowMasks.find(r=>r.y===y)?.ranges||[];
const teeth=(floor,left,right)=>row(floor-3).some(([a,b])=>a<right-3&&b>left+3);
const landed=(x,floor)=>{
  const recent=records.slice(-3).map(r=>r.player);
  return pl&&pl.w<=27&&Math.abs(pl.x-x)<12&&stateAge()>260&&
    recent.every(p=>p&&Math.abs(p.y+p.h-floor)<=6)&&
    Math.max(...recent.map(p=>p.y))-Math.min(...recent.map(p=>p.y))<=3;
};
const crossings=[
  {wait:834,jump:750,target:696,floor:180,left:714,right:822,dir:'left'},
  {wait:696,jump:606,target:552,floor:180,left:570,right:678,dir:'left'},
  {wait:552,jump:426,target:372,floor:180,left:426,right:534,dir:'left'},
  {wait:372,jump:300,target:252,floor:180,left:282,right:354,dir:'left'},
  {wait:156,jump:282,target:336,floor:360,left:174,right:318,dir:'right'},
  {wait:336,jump:480,target:552,landingFloor:360,floor:360,left:354,right:498,dir:'right'},
  {wait:606,jump:654,target:696,floor:360,left:624,right:678,dir:'right',groundWait:true},
  {wait:696,jump:786,target:840,floor:360,left:714,right:822,dir:'right'}
];
let index=Number(state.split(':')[1]||0),c=crossings[index];
if(state==='start'){
  release();mark(options.resumeTrap?'trap-wait-on':options.resumeLower?'descend':'prepare');
  if(options.resumeTrap||options.resumeLower)capture('initial');
}
if(state==='prepare'&&pl&&pl.w<27&&pl.x>=894&&pl.y===114&&
  records.slice(-3).every(r=>r.player&&r.player.w<27&&r.player.x>=894&&r.player.y===114)){
  mark('approach:0');capture('initial');
}
if(state.startsWith('approach:')){
  steer(c.wait);
  if(pl&&Math.abs(pl.x-c.wait)<6){release();mark('wait-on:'+index);capture(state);}
}
if(state.startsWith('wait-on:')&&teeth(c.floor,c.left,c.right))mark('wait-off:'+index);
if(state.startsWith('wait-off:')&&!teeth(c.floor,c.left,c.right)){
  release();mark('run:'+index);capture(state);
}
if(state.startsWith('run:')){
  send(c.dir,true);
  if(pl&&(c.dir==='left'?pl.x<=c.jump:pl.x>=c.jump)){
    release();mark(index===5?'trap-wait-on':c.groundWait?'settle:'+index:'jump:'+index);
    if(index!==5&&!c.groundWait)send('jump',true);capture(state);
  }
}
if(state==='trap-wait-on'){
  steer(480);
  if(teeth(360,534,588)){mark('trap-wait-off');capture(state);}
}
if(state==='trap-wait-off'){
  steer(480);
  if(!teeth(360,534,588)){release();send('jump',true);mark('jump:5');capture(state);}
}
if(state.startsWith('settle:')){
  steer(c.jump);
  if(landed(c.jump,c.floor)){release();send('jump',true);mark('jump:'+index);capture(state);}
}
if(state.startsWith('jump:')){
  steer(c.target);send('jump',count-arrivalFrame<12);
  if(landed(c.target,c.landingFloor||c.floor-36)){
    release();
    mark(index===3?'descend':index===5?'new-step-ready':index===7?'exit':'approach:'+(index+1));capture(state);
  }
}
if(state==='new-step-ready'&&count-arrivalFrame>=2){
  release();send('jump',true);mark('new-step-hop');capture(state);
}
if(state==='new-step-hop'){
  steer(606);send('jump',count-arrivalFrame<12);
  if(landed(606,324)){release();mark('approach:6');capture(state);}
}
if(state==='descend'){
  steer(81);
  if(landed(81,324)){release();mark('approach:4');capture(state);}
}
if(state==='exit')send('right',true);
if(state!=='prepare'&&pl&&(pl.w>70||pl.y>500)){release();mark('death-fall');capture(state);stop=true;}
if(progress[4]){release();mark('successor');capture(state);stop=true;}
