if(count===1){mark('ready');}
if(state==='ready'){
 send('space',count%12<3);
 if(pl&&pl.w<16&&pl.h>=27&&pl.y===367&&pl.x<110){release();mark('start-wait');}
}
const sequence=[
 ['start-wait','up-first',280,288,'ceiling-first-wait'],
 ['ceiling-first-wait','down-first',330,367,'floor-first-wait'],
 ['floor-first-wait','up-second',500,288,'ceiling-second-wait'],
 ['ceiling-second-wait','down-second',570,367,'floor-second-wait'],
 ['floor-second-wait','up-third',740,288,'ceiling-third-wait'],
 ['ceiling-third-wait','down-third',875,367,'floor-right-wait'],
 ['floor-right-wait','up-right',834,72,'upper-right-wait']
];
if(state==='floor-first-wait'){
 steer(409);if(pl&&pl.x>403&&pl.x<420){release();mark('first-floor-prepared');}
}
if(state==='floor-second-wait'){
 steer(621);if(pl&&pl.x>615&&pl.x<630){release();mark('second-floor-prepared');}
}
for(const leg of sequence){
 const waitState=leg[0]==='floor-first-wait'?'first-floor-prepared':leg[0]==='floor-second-wait'?'second-floor-prepared':leg[0];
 if(state===waitState&&stateAge()>120){send('jump',true);mark(leg[1]);}
 if(state===leg[1]){
  steer(leg[2]);if(count-arrivalFrame===4)send('jump',false);
  if(pl&&pl.w<16&&pl.h>=27&&Math.abs(pl.y-leg[3])<2&&Math.abs(pl.x-leg[2])<10){
   release();mark(leg[4]);
  }
 }
}
if(state==='upper-right-wait'){mark('fast-right-ceiling');}
const returnLegs=[
 ['fast-right-ceiling','fast-drop-right',730,151,'fast-right-floor'],
 ['fast-right-floor','fast-rise-right',615,72,'fast-third-ceiling'],
 ['fast-third-ceiling','fast-drop-center',505,151,'fast-center-floor'],
 ['fast-center-floor','fast-rise-center',397,72,'fast-second-ceiling'],
 ['fast-second-ceiling','fast-drop-left',290,151,'fast-left-floor'],
 ['fast-left-floor','fast-rise-left',110,72,'fast-first-ceiling'],
 ['fast-first-ceiling','fast-drop-door',83,151,'door']
];
for(const leg of returnLegs){
 if(state===leg[0]){send('jump',true);send('right',false);send('left',true);mark(leg[1]);}
 if(state===leg[1]){
  if(state==='fast-drop-door')steer(83);else send('left',true);
  if(count-arrivalFrame===3)send('jump',false);
  if(pl&&pl.w<25&&pl.h>=24&&Math.abs(pl.y-leg[3])<2&&pl.x<leg[2]+15){
   send('jump',false);mark(leg[4]);
  }
 }
}
if(state==='door')send('left',true);
if(state==='fast-drop-door'||state==='door'){
 if(missing>5&&lastSeen&&lastSeen.x<120&&lastSeen.y<180){release();mark('exit-transition');stop=true;}
}
if(count%10===0)images.push({state:'frame-'+count,pixels:ctx.getImageData(0,0,960,540)});
if(state!=='ready'&&count>15&&pl&&(pl.w>40||pl.h>50)){release();mark('observed-failure');stop=true;}
if(state!=='ready'&&missing>10&&count>15){release();mark('observed-failure');stop=true;}
if(count===500){release();mark('route-end');stop=true;}
