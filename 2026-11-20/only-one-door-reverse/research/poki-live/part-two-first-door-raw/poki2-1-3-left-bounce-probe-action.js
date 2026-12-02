if(state==='start'){capture('initial');send('right',true);mark('approach');}
if(state==='approach'&&pl&&pl.x>=210){release();capture('waiting-at210');mark('wait-bounce');}
if(state==='wait-bounce'&&stateAge()>5500){capture('bounce-observed');stop=true;}
