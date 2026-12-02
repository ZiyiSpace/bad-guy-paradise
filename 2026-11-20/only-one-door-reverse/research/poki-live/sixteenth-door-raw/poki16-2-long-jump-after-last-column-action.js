if(state==='start'){capture('initial');send('right',true);send('up',true);mark('last-long-jump');}
if(state==='last-long-jump'&&pl&&pl.x>=750&&pl.y>=183){send('up',false);mark('exit-run');capture('landed-right');}
if(state==='exit-run'&&pl&&pl.x>=850){release();mark('exit-transition');capture('exit-transition');}
if(state==='exit-transition'&&stateAge()>2000){capture('successor');stop=true;}
