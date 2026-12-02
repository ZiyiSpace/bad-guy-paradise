if(state==='start'){send('retry',true);mark('ready');}
if(state==='ready'&&count>=arrivalFrame+3){release();mark('prepare');}
if(state==='prepare'&&pl&&pl.w<30&&pl.x<200&&pl.y<180){capture('initial');send('right',true);mark('edge');}
if(state==='edge'&&pl&&pl.x>=210){send('jump',true);capture('left-platform-jump');mark('seat-0');}
const prior=records.slice(0,-1).findLast(r=>r.circles);
const rising=i=>prior?.circles[i]&&circles[i].top<prior.circles[i].top;
const m=/^(seat|ride)-(\d)$/.exec(state);
if(m&&pl&&pl.w<30){
const i=Number(m[2]),aim=circles[i].x-6;steer(aim);
const contact=Math.abs(pl.y+pl.h-circles[i].top)<15&&Math.abs(pl.x-aim)<30;
if(m[1]==='seat'){
if(stateAge()>250)send('jump',false);
if(stateAge()>450&&contact){send('jump',false);capture('circle-contact-'+i);mark('ride-'+i);}
}else if(contact&&circles[i].top>=132&&circles[i].top<=180&&rising(i)){
send('left',false);send('right',true);send('jump',true);capture('depart-circle-'+i);mark(i===4?'exit':'seat-'+(i+1));
}
}
if(state==='exit'&&stateAge()>260)send('jump',false);
if(!['start','ready','prepare','transition'].includes(state)){
if(pl&&pl.w>65){release();capture('collision');mark('death');stop=true;}
if(!pl){release();capture('player-disappeared');mark(lastSeen&&lastSeen.x>760?'transition':'death');if(state==='death')stop=true;}
}
if(state==='transition'&&stateAge()>4500){capture('after-door');mark('successor-observe');stop=true;}
