if(state==='start'&&pl&&pl.w>8&&pl.h>18){capture('initial');send('right',true);mark('first-column');}
if(state==='first-column'&&pl&&pl.x>=260){release();capture('first-column-crossed');mark('settle');}
if(state==='settle'&&count>arrivalFrame+15){capture('second-room-position');stop=true;}
if(!['start'].includes(state)&&pl&&(pl.w>42||pl.h>48)){capture('death-burst');stop=true;}
