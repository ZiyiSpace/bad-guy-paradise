if(state==='start'){send('retry',true);mark('ready');}
if(state==='ready'&&count>=arrivalFrame+3){release();mark('prepare');}
if(state==='prepare'&&pl&&pl.w<30&&pl.x<200&&pl.y<180){capture('initial');send('right',true);mark('edge');}
if(state==='edge'&&pl&&pl.x>=210){send('jump',true);capture('left-platform-jump');mark('seat-first');}
const prior=records.slice(0,-1).findLast(r=>r.circles);
const descending=i=>prior?.circles[i]&&circles[i].top>prior.circles[i].top;
const index=state.includes('second')?2:state.includes('third')?4:0;
const aim=index===0?303:index===2?483:663;
if(['seat-first','seat-second','seat-third'].includes(state)&&pl&&pl.w<30){
steer(aim);if(stateAge()>300)send('jump',false);
if(stateAge()>650&&Math.abs(pl.x-aim)<25&&Math.abs(pl.y+pl.h-circles[index].top)<36){capture('circle-contact-'+index);mark(index===0?'ride-first':index===2?'ride-second':'ride-third');}
}
if(['ride-first','ride-second'].includes(state)&&pl&&pl.w<30){
steer(aim);
if(circles[index].top>=135&&circles[index].top<=162&&descending(index)&&Math.abs(pl.y+pl.h-circles[index].top)<36){
send('right',true);send('left',false);send('jump',true);capture('depart-circle-'+index);mark(index===0?'seat-second':'seat-third');}
}
if(state==='ride-third'&&pl&&pl.w<30){
steer(663);
if(circles[4].top<=156&&Math.abs(pl.y+pl.h-circles[4].top)<36){send('right',true);send('left',false);send('jump',true);capture('right-platform-jump');mark('exit');}
}
if(state==='exit'&&stateAge()>260)send('jump',false);
if(!['start','ready','prepare','transition'].includes(state)){
if(pl&&pl.w>65){release();capture('collision');mark('death');stop=true;}
if(!pl){release();capture('player-disappeared');mark(lastSeen&&lastSeen.x>760?'transition':'death');if(state==='death')stop=true;}
}
if(state==='transition'&&stateAge()>4500){capture('after-door');mark('successor-observe');stop=true;}
