if(state==='start'){send('right',true);mark('cross-fourth-gap');}
if(state==='cross-fourth-gap'&&pl&&pl.x>=918){release();capture('door-alignment');mark('door-wait');}
if(state==='door-wait'&&missing>2){capture('exit-transition');mark('exit-transition');}
if(state==='exit-transition'&&pl&&pl.w>8&&pl.w<35&&pl.h>18&&pl.h<45&&stateAge()>800){capture('next-stage-initial');stop=true;}
if(!['start','exit-transition'].includes(state)&&pl&&(pl.w>42||pl.h>48)){capture('death-burst');stop=true;}
