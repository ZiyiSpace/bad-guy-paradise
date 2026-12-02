const actor=pl&&pl.w<=24&&pl.h>=18&&pl.h<=36;
if(state==='start'){release();capture('transition-start');mark('watch-transition');}
else if(state==='watch-transition'&&actor&&progress[2]){capture('third-stage-arrival');mark('confirmed');}
else if(state==='confirmed'&&stateAge()>800){capture('third-stage-stable');stop=true;}
else if(state==='watch-transition'&&stateAge()>7000){capture('transition-result');stop=true;}
