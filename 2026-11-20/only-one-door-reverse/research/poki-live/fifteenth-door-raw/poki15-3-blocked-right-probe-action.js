if(state==='start'&&pl&&pl.w>8&&pl.h>18){capture('initial');send('right',true);mark('right-probe');}
if(state==='right-probe'&&count>arrivalFrame+90){release();capture('probe-settled');stop=true;}
if(state==='right-probe'&&missing>2){capture('transition-or-missing');mark('missing');}
if(state==='missing'&&pl&&pl.w>8&&pl.w<35&&pl.h>18&&pl.h<45){capture('returned-visible');stop=true;}
if(!['start','missing'].includes(state)&&pl&&(pl.w>42||pl.h>48)){capture('death-burst');stop=true;}
