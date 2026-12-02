if(state==='start'&&pl&&pl.w<30){mark('walk-toward-saw');send('right',true);}
if(state==='walk-toward-saw'&&pl?.x>=425){release();mark('stopped-before-saw');}
if(state==='stopped-before-saw'&&stateAge()>1100){mark('stationary-saw-observed');stop=true;}
if(missing>12&&count>20){release();mark('failed');stop=true;}
