if(state==='start'){capture('initial');send('right',true);mark('right');}
if(state==='right'&&count%12===0){send('right',false);send('right',true);}
if(state==='right'&&pl&&pl.x>=894){capture('right-switch');mark('switch');}
if(state==='switch'&&count%12===0){send('right',false);send('right',true);}
if(['right','switch'].includes(state)&&(!pl||pl.y>480||pl.w>60)){release();capture('failed');mark('failure');}
if(state==='failure'&&stateAge()>1200){capture('stable-failure');stop=true;}
if(state==='switch'&&stateAge()>5500){release();capture('stable-switch-result');stop=true;}
