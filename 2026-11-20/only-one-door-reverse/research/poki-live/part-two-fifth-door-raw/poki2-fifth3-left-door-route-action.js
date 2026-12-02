if(state==='start'){capture('before-retry');send('retry',true);mark('reset');}
else if(state==='reset'&&count-arrivalFrame>2){release();mark('settle');}
else if(state==='settle'&&count-arrivalFrame>12){capture('initial');send('right',true);mark('right-entry');}
else if(state==='right-entry'&&pl&&pl.w<=12&&pl.x>=762){release();capture('side-entry-column');send('jump',true);mark('rise-side');}
else if(state==='rise-side'&&pl&&pl.w<=12&&pl.y<=192){release();capture('upper-layout-change');send('right',true);mark('far-right');}
else if(state==='far-right'&&pl&&pl.w<=12&&pl.x>=906){release();capture('far-right-column');send('jump',true);mark('rise-top');}
else if(state==='rise-top'&&pl&&pl.w<=12&&pl.y<=120){release();capture('top-horizontal');send('left',true);mark('left-to-door');}
else if(state==='left-to-door'&&pl&&pl.w<=12&&pl.x<=408){release();capture('door-left-column');send('jump',true);mark('rise-door');}
else if(state==='rise-door'&&pl&&pl.w<=12&&pl.y<=48){release();capture('door-room');send('right',true);mark('door-right');}
if(progress[3]){release();capture('fourth-stage-confirmed');mark('next-stage');stop=true;}
