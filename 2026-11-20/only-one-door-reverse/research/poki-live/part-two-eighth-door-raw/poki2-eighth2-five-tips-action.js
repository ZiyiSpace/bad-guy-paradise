const actor=pl&&pl.w<=27&&pl.h>=18&&pl.h<=36;
const repeat=name=>{held.delete(name);send(name,true);};
if(state==='start'){release();options.phase=0;capture('initial');mark('button-0');}
if(actor){
  const targets=[906,183,795,327,615,471],centers=[912,192,804,336,624],bottoms=[408,339,264,195,123];
  const n=options.phase,target=targets[n];
  if(pl.x<target-3){send('left',false);repeat('right');}
  else if(pl.x>target+3){send('right',false);repeat('left');}
  else release();
  if(n<5&&Math.abs(pl.x-target)<45&&!terrain(centers[n]/3,(bottoms[n]-6)/3)){
    capture('tip-'+n+'-removed');options.phase++;mark('button-'+options.phase);
  }
  if(n===5&&pl.y<120&&!options.high){options.high=true;capture('high-door-approach');}
}
if(progress[2]){
  release();
  if(state!=='successor'){capture('third-progress');mark('successor');}
  else if(stateAge()>1200){capture('third-stage-entry');stop=true;}
}
if(!actor&&!['successor','dead','button-5'].includes(state))options.missing=(options.missing||0)+1;
else options.missing=0;
if(options.missing>=20){release();capture('lost-actor');mark('dead');}
if(state==='dead'&&stateAge()>1800){capture('death-stable');stop=true;}
