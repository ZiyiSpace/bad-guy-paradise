if(state==='start'){capture('before-retry');send('retry',true);mark('reset');}
else if(state==='reset'&&count-arrivalFrame>2){release();mark('settle');}
else if(state==='settle'&&count-arrivalFrame>12){capture('initial');send('right',true);mark('right');}
else if(state==='right'&&pl&&pl.w<=12&&pl.x>=612){release();capture('right-end');send('jump',true);mark('up-first');}
else if(state==='up-first'&&pl&&pl.w<=12&&pl.y<=375){release();capture('first-horizontal');send('left',true);mark('left-first');}
else if(state==='left-first'&&pl&&pl.w<=12&&pl.x<=306){release();capture('gap-shift-trigger');send('right',true);mark('gap-return');}
else if(state==='gap-return'&&pl&&pl.w<=12&&pl.x>=330){release();capture('gap-return-aligned');send('jump',true);mark('up-second');}
else if(state==='up-second'&&pl&&pl.w<=12&&pl.y<=300){release();capture('second-horizontal');send('right',true);mark('right-second');}
else if(state==='right-second'&&pl&&pl.w<=12&&pl.x>=546){release();capture('right-second-turn');send('jump',true);mark('up-third');}
else if(state==='up-third'&&pl&&pl.w<=12&&pl.y<=228){release();capture('upper-horizontal');send('left',true);mark('drop-trigger');}
else if(state==='drop-trigger'&&pl&&pl.w<=12&&pl.x<=510){release();capture('block-drop-trigger');send('right',true);mark('drop-retreat');}
else if(state==='drop-retreat'&&pl&&pl.w<=12&&pl.x>=546){release();capture('safe-right-column');send('jump',true);mark('up-above-block');}
else if(state==='up-above-block'&&pl&&pl.w<=12&&pl.y<=156){release();capture('above-dropped-block');send('left',true);mark('left-upper');}
else if(state==='left-upper'&&pl&&pl.w<=12&&pl.x<=408){release();capture('left-final-column');send('jump',true);mark('up-to-door');}
else if(state==='up-to-door'&&pl&&pl.w<=12&&pl.y<=84){release();capture('door-horizontal');send('right',true);mark('door-right');}
if(progress[2]){release();capture('third-stage-confirmed');mark('next-stage');stop=true;}
