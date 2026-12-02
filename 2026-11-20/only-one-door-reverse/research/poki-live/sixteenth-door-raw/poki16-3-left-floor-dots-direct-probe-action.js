if(state==='start'){capture('initial');send('right',true);mark('direct-right');}
if(state==='direct-right'&&pl&&pl.x>=230&&pl.w<32){release();mark('edge-inspection');capture('left-edge');}
if(state==='edge-inspection'&&stateAge()>3000){capture('later-edge');stop=true;}
