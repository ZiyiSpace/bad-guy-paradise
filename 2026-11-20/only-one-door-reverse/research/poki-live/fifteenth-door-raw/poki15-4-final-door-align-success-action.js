if(state==='start'){send('left',true);mark('door-align-left');}
if(state==='door-align-left'&&pl&&pl.x<=933){release();mark('door-wait');}
if(state==='door-wait'&&missing>2){capture('exit-transition');mark('exit-transition');}
if(state==='door-wait'&&pl&&pl.y>300){steer(924);}
if(state==='exit-transition'&&pl&&pl.w>8&&pl.w<35&&pl.h>18&&pl.h<45&&stateAge()>800){capture('next-stage-initial');stop=true;}
