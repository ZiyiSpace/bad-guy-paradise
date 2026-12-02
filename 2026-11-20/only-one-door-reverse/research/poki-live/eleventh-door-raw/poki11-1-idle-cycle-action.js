if(state==='start'&&count>20&&pl&&pl.w<30&&pl.y>315){mark('stationary-saw-cycle');}
if(state==='stationary-saw-cycle'&&stateAge()>2500){mark('idle-cycle-finished');stop=true;}
