if(state==='start'){capture('resumed-layout');send('right',true);send('jump',true);mark('exit');}
if(state==='exit'&&stateAge()>250){send('jump',false);mark('to-door');}
if(['exit','to-door'].includes(state)&&count%12===0){send('right',false);send('right',true);}
if(state==='to-door'&&pl&&pl.x>=846&&pl.w<30){capture('door-approach');mark('enter-door');}
if(state==='enter-door'&&(!pl||pl.w>40)){release();capture('transition');mark('settle');}
if(state==='settle'&&stateAge()>2000){capture('successor');stop=true;}
if(['exit','to-door'].includes(state)&&(!pl||pl.y>480||pl.w>60)){release();capture('failed');mark('failure');}
if(state==='failure'&&stateAge()>1500){capture('stable-failure');stop=true;}
