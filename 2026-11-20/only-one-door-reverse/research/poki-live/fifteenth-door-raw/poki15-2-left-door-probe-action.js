if(state==='start'&&pl&&pl.x>875&&pl.w>8&&pl.h>18){capture('initial');send('left',true);mark('left-run');}
if(state==='left-run'&&pl&&pl.x<40){release();capture('door-alignment');mark('door-wait');}
if(state==='door-wait'&&missing>2){capture('exit-transition');mark('exit-transition');}
if(state==='exit-transition'&&pl&&pl.w>8&&pl.w<35&&pl.h>18&&pl.h<45&&stateAge()>900){
capture('next-stage-initial');stop=true;}
if(!['start','exit-transition'].includes(state)&&pl&&(pl.w>42||pl.h>48)){capture('death-burst');stop=true;}
