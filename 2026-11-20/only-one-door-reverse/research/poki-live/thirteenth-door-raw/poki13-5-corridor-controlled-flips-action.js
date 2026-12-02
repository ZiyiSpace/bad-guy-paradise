if(count===1){mark('start-wait');}
const sequence=[
 ['start-wait','up-first',205,288,'ceiling-first-wait'],
 ['ceiling-first-wait','down-first',330,367,'floor-first-wait'],
 ['floor-first-wait','up-second',450,288,'ceiling-second-wait'],
 ['ceiling-second-wait','down-second',570,367,'floor-second-wait'],
 ['floor-second-wait','up-third',700,288,'ceiling-third-wait'],
 ['ceiling-third-wait','down-third',875,367,'floor-right-wait'],
 ['floor-right-wait','up-right',891,72,'upper-right-wait']
];
for(const leg of sequence){
 if(state===leg[0]&&stateAge()>160){send('jump',true);mark(leg[1]);}
 if(state===leg[1]){
  steer(leg[2]);if(count-arrivalFrame===4)send('jump',false);
  if(pl&&pl.w<16&&pl.h>=27&&Math.abs(pl.y-leg[3])<2&&Math.abs(pl.x-leg[2])<10){
   release();mark(leg[4]);
  }
 }
}
if(state==='upper-right-wait'&&stateAge()>150){mark('upper-corridor-ready');stop=true;}
if(count%10===0)images.push({state:'frame-'+count,pixels:ctx.getImageData(0,0,960,540)});
if(missing>10&&count>15){release();mark('observed-failure');stop=true;}
if(count===500){release();mark('route-end');stop=true;}
