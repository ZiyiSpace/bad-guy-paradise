if(state==='start'){capture('middle-start');send('jump',true);mark('middle-rise');}
else if(state==='middle-rise'&&pl&&pl.w<30&&pl.y<=276){release();send('left',true);mark('middle-left');}
else if(state==='middle-left'&&(!pl||pl.w>30||pl.x<=429)){release();capture('middle-contact');mark('third-transfer');}
else if(state==='third-transfer'&&stateAge()>1200&&pl&&pl.w<30&&pl.y===438){send('left',true);capture('lower-arrival');mark('lower-left');}
else if(state==='lower-left'&&pl&&pl.w<30&&pl.x<=552){release();send('jump',true);mark('lower-left-rise');}
else if(state==='lower-left-rise'&&pl&&pl.w<30&&pl.y<=348){release();send('left',true);capture('lower-left-row');mark('lower-left-symbol');}
else if(state==='lower-left-symbol'&&(!pl||pl.w>30||pl.x<=465)){release();capture('lower-left-contact');mark('fourth-transfer');}
else if(state==='fourth-transfer'&&stateAge()>1800&&pl&&pl.w<30&&pl.h<=36){capture('alternate-arrival');stop=true;}
