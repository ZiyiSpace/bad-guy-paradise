if(state==='start'){send('up',true);mark('ready');}
if(state==='ready'&&stateAge()>200){release();mark('prepare');}
if(state==='prepare'&&stateAge()>800&&pl&&pl.x<150&&pl.y>=360&&pl.y<=372&&pl.w<32){
capture('next-stage-initial');stop=true;}
