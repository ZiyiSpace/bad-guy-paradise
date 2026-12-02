if(state==='start'){capture('before-retry');send('retry',true);mark('reset');}
else if(state==='reset'&&count-arrivalFrame>2){release();mark('settle');}
else if(state==='settle'&&count-arrivalFrame>12){capture('initial');send('right',true);mark('right-entry');}
else if(state==='right-entry'&&pl&&pl.w<=12&&pl.x>=546){release();capture('right-entry-column');send('jump',true);mark('rise-first');}
else if(state==='rise-first'&&pl&&pl.w<=12&&pl.y<=375){release();capture('lower-horizontal');send('left',true);mark('center-left');}
else if(state==='center-left'&&pl&&pl.w<=12&&pl.x<=480){release();capture('center-column');send('jump',true);mark('rise-center');}
else if(state==='rise-center'&&pl&&pl.w<=12&&pl.y<=300){release();capture('middle-horizontal');send('left',true);mark('middle-left');}
else if(state==='middle-left'&&pl&&pl.w<=12&&pl.x<=336){release();capture('left-middle-column');send('jump',true);mark('rise-left-middle');}
else if(state==='rise-left-middle'&&pl&&pl.w<=12&&pl.y<=228){release();capture('upper-middle-horizontal');send('left',true);mark('left-outer');}
else if(state==='left-outer'&&pl&&pl.w<=12&&pl.x<=264){release();capture('left-upper-column');send('jump',true);mark('rise-upper');}
else if(state==='rise-upper'&&pl&&pl.w<=12&&pl.y<=120){release();capture('upper-horizontal');send('right',true);mark('upper-center');}
else if(state==='upper-center'&&pl&&pl.w<=12&&pl.x>=402){release();capture('door-left-column');send('jump',true);mark('rise-door');}
else if(state==='rise-door'&&pl&&pl.w<=12&&pl.y<=48){release();capture('door-horizontal');send('right',true);mark('door-right');}
if(progress[3]){release();capture('fourth-stage-confirmed');mark('next-stage');stop=true;}
