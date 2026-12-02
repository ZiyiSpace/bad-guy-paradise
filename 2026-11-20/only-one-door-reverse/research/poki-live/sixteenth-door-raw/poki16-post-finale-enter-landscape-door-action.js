if(state==='start'){capture('gateway-initial');send('right',true);mark('gateway-approach');}
if(state==='gateway-approach'&&pl&&pl.x>=861&&pl.w<32){release();capture('gateway-entry');mark('gateway-wait');}
if(state==='gateway-wait'&&count>=arrivalFrame+120){capture('gateway-successor');stop=true;}
