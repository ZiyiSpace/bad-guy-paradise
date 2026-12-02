const actor=pl&&pl.w<=27&&pl.h>=18&&pl.h<=36;
const repeat=name=>{held.delete(name);send(name,true);};
if(state==='start'){release();options.phase=0;capture('initial');mark('button-0');}
if(actor){
  const targets=[831,723,615,507,399,291,183,39],n=options.phase,target=targets[n];
  if(pl.x<target-3){send('left',false);repeat('right');}
  else if(pl.x>target+3){send('right',false);repeat('left');}
  else release();
  if(n<7&&Math.abs(pl.x-target)<30&&!terrain((840-108*n)/3,128)){
    capture('floor-button-'+n);options.phase++;mark('button-'+options.phase);
  }
  if(n===7&&pl.x<=180&&!options.exitJump){repeat('jump');options.exitJump=true;capture('exit-jump');}
  if(options.exitJump&&stateAge()>450){send('jump',false);}
}
if(progress[3]){
  release();
  if(state!=='successor'){capture('fourth-progress');mark('successor');}
  else if(stateAge()>1200){capture('fourth-stage-entry');stop=true;}
}
if(!actor&&!['successor','dead','button-7'].includes(state))options.missing=(options.missing||0)+1;
else options.missing=0;
if(options.missing>=18){release();capture('lost-actor');mark('dead');}
if(state==='dead'&&stateAge()>1500){capture('death-stable');stop=true;}
