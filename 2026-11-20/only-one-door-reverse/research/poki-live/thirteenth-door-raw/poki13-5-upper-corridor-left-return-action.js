if(count===1)mark('right-ceiling-wait');
const sequence=[
 ['right-ceiling-wait','drop-right',730,151,'right-floor-wait'],
 ['right-floor-wait','rise-right',615,72,'upper-third-wait'],
 ['upper-third-wait','drop-center',505,151,'center-floor-wait'],
 ['center-floor-wait','rise-center',397,72,'upper-second-wait'],
 ['upper-second-wait','drop-left',290,151,'left-floor-wait'],
 ['left-floor-wait','rise-left',179,72,'upper-first-wait'],
 ['upper-first-wait','drop-door',83,151,'door']
];
for(const leg of sequence){
 if(state===leg[0]&&stateAge()>120){send('jump',true);mark(leg[1]);}
 if(state===leg[1]){
  steer(leg[2]);if(count-arrivalFrame===4)send('jump',false);
  if(pl&&pl.w<16&&pl.h>=27&&Math.abs(pl.y-leg[3])<2&&Math.abs(pl.x-leg[2])<10){
   release();mark(leg[4]);
  }
 }
}
if(state==='door')send('left',true);
if(state==='drop-door'||state==='door'){
 if(missing>5&&lastSeen&&lastSeen.x<120&&lastSeen.y<180){release();mark('exit-transition');stop=true;}
}
if(count%10===0)images.push({state:'frame-'+count,pixels:ctx.getImageData(0,0,960,540)});
if(count>10&&pl&&(pl.w>40||pl.h>50)){release();mark('observed-failure');stop=true;}
if(count===360){release();mark('route-end');stop=true;}
