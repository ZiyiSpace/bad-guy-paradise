const actor=pl&&pl.w<=27&&pl.h>=18&&pl.h<=36;
const repeat=name=>{held.delete(name);send(name,true);};
const drive=x=>{
 if(pl.x<x-6){send('left',false);repeat('right');}
 else if(pl.x>x+6){send('right',false);repeat('left');}
 else{send('left',false);send('right',false);}
};
if(state==='start'){
 release();capture('initial');options.step=0;options.side=0;
 if(options.resumeMiddle){mark('center-drop');}
 else{send('retry',true);mark('retry');}
}else if(state==='retry'){
 send('retry',false);
 if(actor&&pl.x<=51&&pl.y>=363&&pl.y<=372&&stateAge()>1000){
  capture('stable-spawn');mark('approach');
 }
}else if(state==='terminal'){
 release();if(stateAge()>1200){capture('terminal');stop=true;}
}else if(state==='successor'){
 release();if(stateAge()>1500){capture('fifth-entry');stop=true;}
}else if(progress[4]&&['right-drop','return-left','terminal'].includes(state)){
 release();capture('five-box-successor');mark('successor');
}else if(!actor){
 release();capture('actor-missing');mark('terminal');
}else if(state==='approach'){
 drive(54);
 if(pl.x>=45&&pl.x<=63&&pl.y>=363&&pl.y<=372){
  send('jump',true);capture('first-takeoff');mark('climb');
 }
}else if(state==='climb'){
 drive(options.side?594:126);send('jump',stateAge()<160);
 const y=330-options.step*36;
 const landed=pl.y>=y-3&&pl.y<=y+3&&stateAge()>300;
 options.stable=landed?(options.stable||0)+1:0;
 if(options.stable>=3){
  capture('side-'+options.side+'-land-'+options.step);options.step++;options.stable=0;
  if(options.step>=8){release();mark('bar-takeoff');}
  else{send('jump',false);send('jump',true);mark('climb');}
 }
}else if(state==='bar-takeoff'){
 drive(options.side?618:150);
 if(Math.abs(pl.x-(options.side?618:150))<=9&&pl.y>=75&&pl.y<=84){
  capture('bar-takeoff-'+options.side);send('jump',true);mark('bar-gap');
 }
}else if(state==='bar-gap'){
 drive(options.side?702:234);send('jump',stateAge()<160);
 if(Math.abs(pl.x-(options.side?702:234))<=9&&pl.y>=75&&pl.y<=84&&stateAge()>380){
  capture('bar-land-'+options.side);release();mark(options.side?'right-drop':'center-drop');
 }
}else if(state==='center-drop'){
 drive(450);
 if(pl.y>=324){capture('below-center-wall');mark('center-cross');}
}else if(state==='center-cross'){
 drive(516);
 if(Math.abs(pl.x-516)<=9&&pl.y>=363&&pl.y<=372&&stateAge()>300){
  capture('middle-floor-right');release();options.side=1;options.step=0;mark('right-approach');
 }
}else if(state==='right-approach'){
 drive(522);
 if(pl.x>=516&&pl.x<=531&&pl.y>=363&&pl.y<=372){
  capture('right-first-takeoff');send('jump',true);mark('climb');
 }
}else if(state==='right-drop'){
 drive(906);
 if(door&&door.x<890){
  capture('door-moving-left-turn');mark('return-left');
 }
}else if(state==='return-left'){
 drive(pl.y>=324?480:516);
 if(pl.x>=780&&pl.x<=810&&stateAge()>400){
  capture('raised-return-block-takeoff');send('jump',true);mark('return-hurdle');
 }
}else if(state==='return-hurdle'){
 drive(516);send('jump',stateAge()<160);
 if(pl.x<750&&stateAge()>380){
  capture('raised-return-block-cleared');mark('return-left-low');
 }
}else if(state==='return-left-low'){
 drive(pl.y>=324?480:516);
}else if(state==='center-inspect'){
 release();if(stateAge()>500){capture('middle-floor');stop=true;}
}else if(state==='bar-inspect'){
 release();if(stateAge()>600){capture('left-bar');stop=true;}
}
