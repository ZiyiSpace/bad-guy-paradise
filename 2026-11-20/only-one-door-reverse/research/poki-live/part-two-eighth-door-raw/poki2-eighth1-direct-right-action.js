const actor=pl&&pl.w<=27&&pl.h>=18&&pl.h<=36;
const repeat=name=>{held.delete(name);send(name,true);};
if(state==='start'){release();mark('ready');}
else if(state==='ready'&&actor&&pl.x<120&&pl.y>=300&&stateAge()>500){
  capture('initial');send('right',true);mark('direct-right');
}
if(state==='direct-right'&&actor){
  if(pl.x>=210&&!options.firstColumn){options.firstColumn=true;capture('first-column-approach');}
  if(pl.x>=450&&!options.center){options.center=true;capture('center-approach');}
  if(pl.x>=750&&!options.lastColumn){options.lastColumn=true;capture('last-column-approach');}
  repeat('right');
}
if(progress[1]){
  release();
  if(state!=='successor'){capture('second-progress');mark('successor');}
  else if(stateAge()>1000){capture('second-stage-entry');stop=true;}
}
if(state==='direct-right'&&!actor){options.missing=(options.missing||0)+1;}
else options.missing=0;
if(options.missing>=12){release();capture('lost-actor');mark('dead');}
if(state==='dead'&&stateAge()>1500){capture('death-stable');stop=true;}
if(state==='ready'&&stateAge()>4000&&!actor){capture('no-actor');stop=true;}
