if(state==='start'){capture('current');mark('settle');}
if(state==='settle'&&pl&&pl.w<30){capture('fifth-initial');mark('initial-observed');stop=true;}
