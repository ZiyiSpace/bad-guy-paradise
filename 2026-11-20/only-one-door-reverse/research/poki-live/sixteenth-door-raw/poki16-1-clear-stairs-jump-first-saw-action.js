if(state==='start'){send('right',true);mark('ready');}
if(state==='ready'&&stateAge()>250){release();mark('prepare');}
if(state==='prepare'&&stateAge()>900&&pl&&pl.x<120&&pl.y>250&&pl.w<32){capture('initial');send('right',true);mark('trigger-first');}
if(state==='trigger-first'&&pl&&pl.x>=200){send('right',false);send('left',true);mark('return-stairs');capture('first-trigger');}
if(state==='return-stairs'&&pl&&pl.x<=128){send('up',true);mark('jump-first');capture('jump-first');}
if(state==='jump-first'&&pl&&pl.x<=60){release();mark('wait-first');capture('left-stairs');}
if(state==='wait-first'&&count>arrivalFrame+22){send('right',true);mark('follow-first');}
if(state==='follow-first'&&pl&&pl.x>710){release();mark('second-trigger');capture('second-trigger');stop=true;}
