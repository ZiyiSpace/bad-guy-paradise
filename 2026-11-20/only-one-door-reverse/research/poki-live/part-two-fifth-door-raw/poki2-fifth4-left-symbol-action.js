if(state==='start'){capture('initial');send('left',true);mark('left-to-symbol');}
else if(state==='left-to-symbol'&&pl&&pl.w<45&&pl.x<=224){release();capture('symbol-contact');mark('observe-transfer');}
else if(state==='observe-transfer'&&stateAge()>2300){capture('after-symbol');stop=true;}
