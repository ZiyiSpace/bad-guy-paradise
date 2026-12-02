if(state==='start'){capture('fourth-stable-initial');send('left',true);mark('drop-left');}
if(state==='drop-left'&&pl&&pl.x<=147&&pl.y>=360){release();capture('left-floor-arrival');mark('floor-settle');}
if(state==='floor-settle'&&stateAge()>350){send('right',true);mark('left-door-approach');}
if(state==='left-door-approach'&&pl&&pl.x>=204){release();capture('left-door-response');mark('pause');}
if(state==='pause'&&stateAge()>700){capture('left-door-stable-result');stop=true;}
if(progress[4]&&state!=='success'){release();capture('five-hud-marks');mark('success');}
if(state==='success'&&stateAge()>850){capture('stable-next-room');stop=true;}
if(pl&&pl.y>490){release();capture('fell');stop=true;}
