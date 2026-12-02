if(state==='start'){capture('lower-filled-start');send('right',true);mark('lower-to-door');}
if(state==='lower-to-door'&&pl&&pl.x>726){capture('door-approach');mark('door-contact');}
if(state==='door-contact'&&(!pl||(pl.y<200&&pl.x>600))){release();capture('door-transition');mark('next-room');}
if(state==='next-room'&&stateAge()>900){capture('next-room-stable');stop=true;}
if(pl&&(pl.w>60||pl.h>70)&&state!=='next-room'){release();capture('particles');mark('failed');}
if(state==='failed'&&stateAge()>800)stop=true;
