if(state==='start'){capture('initial');send('right',true);mark('right');}
if(state==='right'&&count%12===0){send('right',false);send('right',true);}
if(state==='right'&&(!pl||pl.y>480||pl.w>60)){release();capture('route-end');mark('settle');}
if(state==='settle'&&stateAge()>1400){capture('stable-result');stop=true;}
