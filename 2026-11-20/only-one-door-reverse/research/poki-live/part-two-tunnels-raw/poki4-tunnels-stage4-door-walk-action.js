if(state==='start'){capture('shaft-start');send('right',true);mark('approach');}
if(state==='approach'&&pl&&pl.x>=867){release();capture('shaft-entry');mark('fall');}
if(state==='fall'&&pl&&pl.y>200){capture('shaft-descending');mark('descend');}
if(['fall','descend'].includes(state)&&progress[4]){release();capture('fifth-hud');mark('arrival');}
if(state==='arrival'&&stateAge()>1400){capture('next-room-stable');stop=true;}
if(!['arrival','failed'].includes(state)&&pl&&(pl.w>60||pl.h>70)){release();capture('particles');mark('failed');}
if(state==='failed'&&stateAge()>1200){capture('after-particles');stop=true;}
