if(state==='start'){capture('before-retry');send('retry',true);mark('reset');}
else if(state==='reset'&&count-arrivalFrame>2){release();mark('settle');}
else if(state==='settle'&&count-arrivalFrame>12){capture('initial');send('right',true);mark('right-entry');}
else if(state==='right-entry'&&pl&&pl.w<=12&&pl.x>=762){release();capture('side-entry-column');send('jump',true);mark('rise-side');}
else if(state==='rise-side'&&pl&&pl.w<=12&&pl.y<=192){release();capture('upper-layout-change');mark('wait-layout');}
else if(state==='wait-layout'&&count-arrivalFrame>12){send('down',true);mark('down-return');}
else if(state==='down-return'&&pl&&pl.w<=12&&pl.y>=222){release();capture('down-one-cell');send('left',true);mark('left-center');}
else if(state==='left-center'&&pl&&pl.w<=12&&pl.x<=480){release();capture('new-center-column');send('jump',true);mark('rise-center');}
else if(state==='rise-center'&&pl&&pl.w<=12&&pl.y<=120){release();capture('top-horizontal');send('left',true);mark('left-door-column');}
else if(state==='left-door-column'&&pl&&pl.w<=12&&pl.x<=408){release();capture('door-left-column');send('jump',true);mark('rise-door');}
else if(state==='rise-door'&&pl&&pl.w<=12&&pl.y<=48){release();capture('door-room');send('right',true);mark('door-right');}
if(progress[3]){release();capture('fourth-stage-confirmed');mark('next-stage');stop=true;}
