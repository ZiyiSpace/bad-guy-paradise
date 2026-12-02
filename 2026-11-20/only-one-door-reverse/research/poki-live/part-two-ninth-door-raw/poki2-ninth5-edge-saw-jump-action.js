const actor=pl&&pl.w<=27&&pl.h>=18&&pl.h<=36;
const repeat=name=>{held.delete(name);send(name,true);};
const drive=x=>{
 if(pl.x<x-6){send('left',false);repeat('right');}
 else if(pl.x>x+6){send('right',false);repeat('left');}
 else{send('left',false);send('right',false);}
};
const stairs=[[444,330],[378,294],[378,258],[378,222],[450,222],[594,222],[654,186],[654,150],[594,114],[516,114],[486,78]];
if(options.entered&&performance.now()-options.enterTime>180)send('enter',false);
if(state==='start'){
 release();capture('initial');options.step=0;
 if(!options.skipRetry)send('retry',true);
 mark('retry');
}else if(state==='retry'){
 send('retry',false);
 if(stateAge()>1200&&!options.entered&&!actor){
  options.entered=true;options.enterTime=performance.now();send('enter',true);
 }
 const spawn=actor&&pl.w===12&&pl.h===30&&pl.x>=468&&pl.x<=480&&pl.y>=366&&pl.y<=369&&stateAge()>1000;
 options.spawnStable=spawn?(options.spawnStable||0)+1:0;
 if(options.spawnStable>=3){
  send('enter',false);capture('stable-spawn');send('jump',true);mark('climb');
 }
}else if(state==='terminal'){
 release();if(stateAge()>1200){capture('terminal');stop=true;}
}else if(!actor){
 release();capture('actor-missing');mark('terminal');
}else if(state==='climb'){
 const [x,y]=stairs[options.step];drive(x);send('jump',stateAge()<160);
 const landed=Math.abs(pl.x-x)<=12&&pl.y>=y-3&&pl.y<=y+3&&stateAge()>350;
 options.stable=landed?(options.stable||0)+1:0;
 if(options.stable>=3){
  capture('stair-land-'+options.step);options.step++;options.stable=0;
  if(options.step>=stairs.length){release();mark('door');}
  else if(options.step===5){release();mark('center-align');}
  else if(options.step===8){release();mark('upper-align');}
  else if(options.step===9){release();mark('final-align');}
  else{send('jump',false);send('jump',true);mark('climb');}
 }
}else if(state==='upper-align'){
 drive(630);
 if(Math.abs(pl.x-630)<=9&&pl.y>=147&&pl.y<=153){
  capture('upper-right-takeoff');send('jump',true);mark('climb');
 }
}else if(state==='center-align'){
 drive(510);
 if(Math.abs(pl.x-510)<=9&&pl.y>=219&&pl.y<=225){
  capture('central-right-takeoff');send('jump',true);mark('climb');
 }
}else if(state==='final-align'){
 drive(564);
 if(pl.x>=564&&pl.x<=573&&pl.y>=111&&pl.y<=117){
  capture('saw-clearance-takeoff');send('jump',true);mark('climb');
 }
}else if(state==='door'){
 drive(474);
}
