if(state==='start'){capture('initial');send('right',true);send('up',true);mark('upper-dot-jump');}
if(state==='upper-dot-jump'&&count>arrivalFrame+8){send('up',false);mark('upper-dot-run');}
if(state==='upper-dot-run'&&pl&&pl.x>=603&&pl.w<32){release();mark('right-upper-edge');capture('right-upper-edge');}
if(state==='right-upper-edge'&&stateAge()>1800){capture('later-upper-edge');stop=true;}
