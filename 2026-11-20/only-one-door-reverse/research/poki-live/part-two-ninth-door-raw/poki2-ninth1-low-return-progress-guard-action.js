const actor=pl&&pl.w<=27&&pl.h>=18&&pl.h<=36;
const repeat=name=>{held.delete(name);send(name,true);};
const drive=x=>{
 if(pl.x<x-6){send('left',false);repeat('right');}
 else if(pl.x>x+6){send('right',false);repeat('left');}
 else{send('left',false);send('right',false);}
};
const climbs=[[780,294],[714,258],[780,222],[714,186],[780,150],[714,114],[780,78],[714,42]];
const descents=[[174,78],[246,114],[174,150],[246,186],[174,222],[216,234],[174,330]];
if(state==='start'){
 release();capture('initial');options.step=0;options.gapCrossed=false;send('retry',true);mark('retry');
}else if(state==='retry'){
 send('retry',false);
 if(actor&&pl.x>=855&&pl.y>=327&&stateAge()>1000){capture('spawn');mark('approach');}
}else if(state==='successor'){
 release();if(stateAge()>1500){capture('second-entry');stop=true;}
}else if(progress[1]&&['door','terminal'].includes(state)){
 release();
 capture('two-box-successor');mark('successor');
}else if(state==='terminal'){
 release();if(stateAge()>1200){capture('terminal');stop=true;}
}else if(state==='top-gap'){
 send('right',false);repeat('left');send('jump',stateAge()<160);
 if(stateAge()>460&&actor&&pl.x<462&&pl.y+pl.h<=78){
  capture('central-gap-left-landing');options.gapCrossed=true;mark('top-cross');
 }else if(stateAge()>900&&!actor){
  release();capture('gap-actor-missing');mark('terminal');
 }
}else if(!actor){
 release();capture('actor-missing');mark('terminal');
}else if(state==='approach'){
 drive(816);
 if(pl.x>=807&&pl.x<=825&&pl.y>=327){capture('first-hop');send('jump',true);mark('climb');}
}else if(state==='climb'){
 const [x,y]=climbs[options.step];
 drive(x);send('jump',stateAge()<160);
 const foot=pl.y+pl.h;
 const landed=Math.abs(pl.x-x)<=9&&foot>=y+24&&foot<=y+33&&stateAge()>300;
 options.stable=landed?(options.stable||0)+1:0;
 if(options.stable>=3){
  send('jump',false);capture('climb-land-'+options.step);options.step++;options.stable=0;
  if(options.step===climbs.length){mark('top-cross');}
  else if(options.step===6){mark('align-upper');}
  else{mark('climb');send('jump',true);}
 }
}else if(state==='align-upper'){
 drive(738);
 if(pl.x>=732&&pl.x<=744&&pl.y>=111&&pl.y<=120&&stateAge()>160){
  capture('edge-clear-of-roof');send('jump',true);mark('climb');
 }
}else if(state==='top-cross'){
 if(!options.gapCrossed){
  drive(516);
  if(pl.x>=507&&pl.x<=525&&pl.y+pl.h<=78){
   capture('central-gap-takeoff');send('jump',true);mark('top-gap');
  }
 }else{
  drive(216);
  if(pl.x<=225&&pl.y+pl.h<=78){capture('left-top');options.step=0;mark('descend');}
 }
}else if(state==='descend'){
 const [x,y]=descents[options.step];drive(x);
 const last=options.step===descents.length-1;
 if(Math.abs(pl.x-x)<=12&&pl.y+pl.h>=y+27&&(!last||pl.y+pl.h<=366)){
  capture('descend-land-'+options.step);options.step++;
  mark(options.step===descents.length?'door':'descend');
 }
}else if(state==='door'){
 drive(78);
}
