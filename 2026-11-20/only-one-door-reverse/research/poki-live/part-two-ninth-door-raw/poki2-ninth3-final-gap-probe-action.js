const actor=pl&&pl.w<=27&&pl.h>=18&&pl.h<=36;
const repeat=name=>{held.delete(name);send(name,true);};
const drive=x=>{
 if(pl.x<x-6){send('left',false);repeat('right');}
 else if(pl.x>x+6){send('right',false);repeat('left');}
 else{send('left',false);send('right',false);}
};
const stairs=[[162,258],[162,222],[162,186],[126,150],[186,114],[234,78]];
if(state==='start'){
 release();capture('initial');options.step=0;
 if(options.resumeFinal){mark('final-takeoff');}
 else if(options.resumeRight){mark('right-approach');}
 else{send('retry',true);mark('retry');}
}else if(state==='retry'){
 send('retry',false);
 if(actor&&pl.x<=51&&pl.y>=255&&pl.y<=264&&stateAge()>1000){
  capture('stable-spawn');mark('approach');
 }
}else if(state==='terminal'){
 release();if(stateAge()>1200){capture('terminal');stop=true;}
}else if(state==='successor'){
 release();if(stateAge()>1500){capture('fourth-entry');stop=true;}
}else if(progress[3]&&['final-gap','door'].includes(state)){
 release();capture('four-box-successor');mark('successor');
}else if(!actor){
 release();capture('actor-missing');mark('terminal');
}else if(state==='approach'){
 drive(54);
 if(pl.x>=45&&pl.x<=63&&pl.y>=255&&pl.y<=264){
  send('jump',true);capture('first-takeoff');mark('climb');
 }
}else if(state==='climb'){
 const [x,y]=stairs[options.step];drive(x);send('jump',stateAge()<160);
 const landed=Math.abs(pl.x-x)<=9&&pl.y>=y-3&&pl.y<=y+3&&stateAge()>(options.step===5?450:300);
 options.stable=landed?(options.stable||0)+1:0;
 if(options.stable>=3){
  capture('stair-land-'+options.step);options.step++;options.stable=0;
  if(options.step>=stairs.length){release();mark('first-gap-takeoff');}
  else{send('jump',false);send('jump',true);mark('climb');}
 }
}else if(state==='first-gap-takeoff'){
 drive(258);
 if(Math.abs(pl.x-258)<=9&&pl.y>=75&&pl.y<=84){
  capture('first-gap-takeoff');send('jump',true);mark('first-gap');
 }
}else if(state==='first-gap'){
 drive(366);send('jump',stateAge()<160);
 if(Math.abs(pl.x-366)<=18&&pl.y>=147&&pl.y<=153&&stateAge()>600){
  capture('central-lower-land');release();mark('middle-approach');
 }
}else if(state==='middle-approach'){
 drive(408);
 if(Math.abs(pl.x-408)<=9&&pl.y>=147&&pl.y<=153){
  capture('middle-short-takeoff');send('jump',true);mark('middle-up');
 }
}else if(state==='middle-up'){
 drive(444);send('jump',stateAge()<160);
 if(Math.abs(pl.x-444)<=9&&pl.y>=111&&pl.y<=117&&stateAge()>340){
  capture('middle-short-land');send('jump',false);send('jump',true);mark('moved-top-up');
 }
}else if(state==='moved-top-up'){
 drive(486);send('jump',stateAge()<160);
 if(Math.abs(pl.x-486)<=9&&pl.y>=75&&pl.y<=84&&stateAge()>340){
  capture('moved-top-land');release();mark('second-gap-takeoff');
 }
}else if(state==='second-gap-takeoff'){
 drive(510);
 if(Math.abs(pl.x-510)<=9&&pl.y>=75&&pl.y<=84){
  capture('second-gap-takeoff');send('jump',true);mark('second-gap');
 }
}else if(state==='second-gap'){
 drive(594);send('jump',stateAge()<160);
 if(Math.abs(pl.x-594)<=9&&pl.y>=75&&pl.y<=84&&stateAge()>380){
  capture('right-top-landing');release();mark('right-approach');
 }
}else if(state==='right-approach'){
 drive(714);
 if(pl.x>=702&&pl.y>=111&&pl.y<=117&&stateAge()>600){
  capture('right-lower-land');release();mark('final-takeoff');
 }
}else if(state==='final-takeoff'){
 drive(738);
 if(pl.x>=732&&pl.x<=747&&pl.y>=111&&pl.y<=117){
  capture('final-gap-takeoff');send('jump',true);mark('final-gap');
 }
}else if(state==='final-gap'){
 drive(906);send('jump',stateAge()<160);
 if(pl.x>=882&&pl.y>=240){capture('door-approach');mark('door');}
}else if(state==='door'){
 drive(906);
}else if(state==='right-inspect'){
 release();if(stateAge()>600){capture('right-lower');stop=true;}
}
