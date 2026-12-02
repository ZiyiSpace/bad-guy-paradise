if(state==='start'){send('retry',true);mark('prepare');}
if(state==='prepare'&&stateAge()>100){send('retry',false);mark('ready');}
if(state==='ready'&&pl&&pl.w<30&&pl.h<45&&stateAge()>800){capture('initial');send('right',true);mark('straight');}
if(state==='straight'&&count%12===0){send('right',false);send('right',true);}
if(state==='straight'&&pl&&pl.w<30&&pl.y>505){release();mark('falling');capture('falling-off-board');}
if(state==='falling'&&stateAge()>1800){capture('stable-failure');stop=true;}
if(state==='straight'&&stateAge()>20000){release();capture('final-route');stop=true;}
