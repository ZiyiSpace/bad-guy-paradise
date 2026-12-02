if(state==='start'){capture('initial');mark('wait-peak');}
if(state==='wait-peak'&&centerObstacleBottom>=390){
send('right',true);capture('peak-start-crossing');mark('run-exit');}
if(state==='run-exit'&&!pl){release();capture('door-entry');mark('transition');}
if(state==='transition'&&progress[2]){capture('third-stage');mark('successor');stop=true;}
