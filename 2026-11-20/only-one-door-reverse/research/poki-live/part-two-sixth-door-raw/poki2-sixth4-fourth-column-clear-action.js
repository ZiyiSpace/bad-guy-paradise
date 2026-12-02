const actor=pl&&pl.w<=24&&pl.h>=18&&pl.h<=36;
const pots=coloredObjects.filter(o=>o.w>=21&&o.w<=30&&o.h>=30&&o.h<=36&&o.y<361);
const lowest=pots.length>=7?Math.max(...pots.map(o=>o.y)):null;
if(['center-fourth','wait-fourth-exit'].includes(state)&&pots.some(o=>Math.abs(o.x-108)<=12&&o.y>=330)){
 if(!options.fourthLanded)capture('fourth-low-fast-route');
 options.fourthLanded=true;
}
const reversed=x=>{send('right',actor&&pl.x>x+3);send('left',actor&&pl.x<x-3);};
if(actor&&state==='exit'&&pl.x<90)options.exitNear=true;
if(!['start','reset','ready','transition','success-watch'].includes(state)&&!options.exitNear){
 options.missingActor=actor?0:(options.missingActor||0)+1;
 if(options.missingActor>4){release();capture('route-death');stop=true;}
}
if(!stop&&state==='start'){release();send('retry',true);mark('reset');}
else if(!stop&&state==='reset'&&count-arrivalFrame>=5&&stateAge()>150){send('retry',false);mark('ready');}
else if(!stop&&state==='ready'&&actor&&stateAge()>1400){capture('initial');send('left',true);mark('to-bump');}
else if(!stop&&state==='to-bump'&&actor&&pl.x<=750){capture('bump-approach');send('jump',true);mark('jump-bump');}
else if(!stop&&state==='jump-bump'&&actor&&(pl.x<=690||stateAge()>340)){release();send('right',true);capture('reverse-input');mark('to-first');}
else if(!stop&&state==='to-first'&&actor&&pl.x<=588){release();capture('first-gap');mark('wait-first');}
else if(!stop&&state==='wait-first'&&lowest!==null&&lowest>=300){capture('first-low');mark('to-second');}
else if(!stop&&state==='to-second'){reversed(390);if(actor&&Math.abs(pl.x-390)<9){release();capture('second-gap');mark('wait-second');}}
else if(!stop&&state==='wait-second'&&lowest!==null&&lowest>=300){capture('second-low');mark('to-third');}
else if(!stop&&state==='to-third'){reversed(534);if(actor&&Math.abs(pl.x-534)<9){release();capture('third-gap');mark('wait-third');}}
else if(!stop&&state==='wait-third'&&lowest!==null&&lowest>=300){capture('third-low');mark(options.boostExit?'settle-third':'center-fourth');}
else if(!stop&&state==='settle-third'&&stateAge()>1200){capture('third-cleared-before-button');mark('center-fourth');}
else if(!stop&&state==='center-fourth'){
 if(options.boostExit){
  send('left',true);
  if(actor)options.turnMax=Math.max(options.turnMax||0,pl.x);
  if(actor&&options.turnMax>=624&&pl.x<options.turnMax-27){
   release();capture('second-button-pressed');mark('wait-fourth-exit');
  }
 }else reversed(options.fourthX||552);
 if(actor&&Math.abs(pl.x-(options.fourthX||552))<6){
  release();capture('fourth-position');
  if(options.buttonRetest){send('left',true);mark('button-retest');}
  else mark('hold-final');
 }
}
else if(!stop&&state==='wait-fourth-exit'){
 const busy=platforms.some(q=>q.x>=100&&q.x<=510&&q.y>=270&&q.y<390&&q.h>45)||
  coloredObjects.some(o=>o.x>=100&&o.x<=510&&o.y>=270&&o.area>200);
 if(options.fourthLanded&&!busy){
  options.clearFrames=(options.clearFrames||0)+1;
  if(options.clearFrames>=4){capture('fourth-cleared-fast-route');send('left',true);mark('exit');}
 }else options.clearFrames=0;
}
else if(!stop&&state==='button-retest'&&stateAge()>300){capture('button-retest-result');release();mark('button-rest');}
else if(!stop&&state==='button-rest'&&stateAge()>500){capture('button-rest-result');stop=true;}
const middlePot=pots.find(o=>Math.abs(o.x-(options.potX||504))<=12&&o.y>=(options.jumpAt||348)&&o.y<361);
if(!stop&&state==='hold-final'&&stateAge()>2000&&middlePot){
 capture('diagonal-middle-low');
 if(options.doJump!==false)send('jump',true);
 if(options.jumpDirection)send(options.jumpDirection,true);
 mark('jump-diagonal');
}
else if(!stop&&state==='jump-diagonal'&&stateAge()>(options.jumpHold||160)){
 release();capture('diagonal-jump');mark('settle-diagonal');
}
else if(!stop&&state==='settle-diagonal'&&stateAge()>3500){capture('all-rain-cleared');send('right',true);mark('exit');}
else if(!stop&&state==='exit'&&options.boostExit&&actor&&pl.x<=190&&!options.wallJump){
 options.wallJump=true;send('jump',true);capture('exit-wall-jump');
}
else if(!stop&&state==='exit'&&options.exitNear&&!actor){release();capture('door-transition');mark('transition');}
else if(!stop&&['exit','transition'].includes(state)&&progress[4]){release();capture('fifth-progress');mark('success-watch');}
else if(!stop&&state==='success-watch'&&stateAge()>1400){capture('fifth-stable');stop=true;}
