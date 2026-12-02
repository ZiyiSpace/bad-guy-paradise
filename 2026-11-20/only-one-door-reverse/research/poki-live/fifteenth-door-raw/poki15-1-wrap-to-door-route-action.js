if(state==='start'&&pl){capture('probe-start');send('right',true);mark('toward-right-edge');}
if(state==='toward-right-edge'&&pl&&pl.x<100){capture('horizontal-wrap');mark('wrapped-left');}
if(state==='wrapped-left'&&pl&&pl.x>=428){release();capture('door-column-arrival');mark('door-wait');}
if(state==='door-wait'&&(!pl||pl.y<3)&&missing>1){mark('exit-transition');}
if(state==='door-wait'&&pl&&pl.x<460&&pl.y>=180&&pl.y<222){capture('door-height');}
if(state==='exit-transition'&&pl&&pl.x>100&&pl.h<40&&stateAge()>800){capture('next-stage');stop=true;}
