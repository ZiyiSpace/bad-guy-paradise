if(state==='start'){capture('initial');send('right',true);send('up',true);mark('second-hidden-step');}
if(state==='second-hidden-step'&&count>arrivalFrame+8){send('up',false);mark('second-step-land');}
if(state==='second-step-land'&&count>arrivalFrame+3&&pl&&pl.x>=579&&pl.y>=72&&pl.y<=84&&pl.w<32){
send('up',true);mark('third-hidden-step');capture('third-hidden-step');}
if(state==='third-hidden-step'&&count>arrivalFrame+8){send('up',false);mark('top-trap-fall');capture('top-trap-fall');}
if(state==='top-trap-fall'&&pl&&pl.x>654&&pl.w<32){release();mark('fall-inspection');capture('fall-inspection');}
if(state==='fall-inspection'&&stateAge()>2200){capture('later-fall');stop=true;}
