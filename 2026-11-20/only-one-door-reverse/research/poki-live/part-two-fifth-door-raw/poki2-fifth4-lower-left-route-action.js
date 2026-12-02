if(state==='start'){capture('before-retry');send('retry',true);mark('reset');}
else if(state==='reset'&&count-arrivalFrame>2){release();mark('settle');}
else if(state==='settle'&&pl&&pl.w<30&&pl.h<=36&&stateAge()>500){capture('initial');send('left',true);mark('connector');}
else if(state==='connector'&&pl&&pl.w<30&&pl.x<=333){release();send('jump',true);mark('top-rise');}
else if(state==='top-rise'&&pl&&pl.w<30&&pl.y<=129){release();send('right',true);capture('top-row');mark('top-symbol');}
else if(state==='top-symbol'&&pl&&pl.w<30&&pl.x>=627){release();capture('top-contact');mark('first-transfer');}
else if(state==='first-transfer'&&stateAge()>1000&&pl&&pl.w<30&&pl.y===366){send('right',true);capture('left-L-arrival');mark('left-L-right');}
else if(state==='left-L-right'&&pl&&pl.w<30&&pl.x>=177){release();send('jump',true);mark('left-L-rise');}
else if(state==='left-L-rise'&&pl&&pl.w<30&&pl.y<=309){release();send('left',true);mark('left-L-symbol');}
else if(state==='left-L-symbol'&&pl&&pl.w<30&&pl.x<=132){release();capture('left-L-contact');mark('second-transfer');}
else if(state==='second-transfer'&&stateAge()>1000&&pl&&pl.w<30&&pl.x===618&&pl.y===366){send('jump',true);capture('middle-arrival');mark('middle-rise');}
else if(state==='middle-rise'&&pl&&pl.w<30&&pl.y<=276){release();send('left',true);mark('middle-left');}
else if(state==='middle-left'&&pl&&pl.w<30&&pl.x<=423){release();capture('middle-contact');mark('third-transfer');}
else if(state==='third-transfer'&&stateAge()>1000&&pl&&pl.w<30&&pl.y===438){send('left',true);capture('lower-arrival');mark('lower-left');}
else if(state==='lower-left'&&pl&&pl.w<30&&pl.x<=549){release();send('jump',true);mark('lower-left-rise');}
else if(state==='lower-left-rise'&&pl&&pl.w<30&&pl.y<=345){release();send('left',true);capture('lower-left-row');mark('lower-left-symbol');}
else if(state==='lower-left-symbol'&&pl&&pl.w<30&&pl.x<=462){release();capture('lower-left-contact');mark('fourth-transfer');}
else if(state==='fourth-transfer'&&stateAge()>1800&&pl&&pl.w<30&&pl.h<=36){capture('alternate-arrival');stop=true;}
