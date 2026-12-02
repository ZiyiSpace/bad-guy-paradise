const actor=pl&&pl.w<=27&&pl.h>=18&&pl.h<=36;
const repeat=name=>{held.delete(name);send(name,true);};
const drive=x=>{
 if(pl.x<x-6){send('left',false);repeat('right');}
 else if(pl.x>x+6){send('right',false);repeat('left');}
 else{send('left',false);send('right',false);}
};
const centerDrive=x=>{
 const center=pl.x+pl.w/2;
 if(center<x-3){send('left',false);repeat('right');}
 else if(center>x+3){send('right',false);repeat('left');}
 else{send('left',false);send('right',false);}
};
const ladders=[78,294,510,726],shafts=[186,402,618,834];
if(state==='start'){
 release();capture('initial');options.step=0;options.column=0;
 send('retry',true);mark('retry');
}else if(state==='retry'){
 send('retry',false);
 if(actor&&pl.x>=72&&pl.x<=87&&pl.y>=399&&stateAge()>1000){
  capture('stable-spawn');send('jump',true);mark('climb');
 }
}else if(state==='successor'){
 release();if(stateAge()>1500){capture('third-entry');stop=true;}
}else if(progress[2]&&['door','terminal'].includes(state)){
 release();capture('three-box-successor');mark('successor');
}else if(state==='terminal'){
 release();if(stateAge()>1200){capture('terminal');stop=true;}
}else if(!actor){
 release();capture('actor-missing');mark('terminal');
}else if(state==='climb'){
 drive(ladders[options.column]);
 const target=366-options.step*36;
 send('jump',stateAge()<160);
 const landed=pl.y>=target-3&&pl.y<=target+3&&stateAge()>300;
 options.stable=landed?(options.stable||0)+1:0;
 if(options.stable>=3){
  capture('column-'+options.column+'-land-'+options.step);
  options.step++;options.stable=0;
  if(options.step>=9){release();mark(options.column===1?'middle-takeoff':'drop');}
  else{send('jump',false);send('jump',true);mark('climb');}
 }
}else if(state==='drop'){
 if(pl.y>=114)centerDrive(shafts[options.column]+30);
 else drive(shafts[options.column]);
 if(pl.y>=396){
  capture('column-'+options.column+'-bottom');
  options.column++;options.step=0;
  mark(options.column===4?'door':'next-ladder');
 }
}else if(state==='bottom-hop'){
 centerDrive(444);send('jump',stateAge()<160);
 if(pl.x>=429&&stateAge()>300){
  capture('second-bottom-spike-crossed');mark('next-ladder');
 }
}else if(state==='middle-takeoff'){
 drive(366);
 if(pl.x>=357&&pl.x<=375&&pl.y>=75&&pl.y<=84){
  capture('middle-gap-takeoff');send('jump',true);mark('middle-gap');
 }
}else if(state==='middle-gap'){
 drive(444);send('jump',stateAge()<160);
 if(pl.x>=429&&pl.y>=75&&pl.y<=84&&stateAge()>380){
  capture('middle-gap-right-landing');options.column=2;mark('drop');
 }
}else if(state==='next-ladder'){
 drive(ladders[options.column]);
 if(Math.abs(pl.x-ladders[options.column])<=9&&pl.y>=399){
  capture('column-'+options.column+'-start');send('jump',true);mark('climb');
 }
}else if(state==='door'){
 drive(870);
}
