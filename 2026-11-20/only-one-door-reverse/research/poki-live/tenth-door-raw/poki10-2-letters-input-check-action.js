if(count===1){mark('restart');send('space',true);}
if(count===3)send('space',false);
if(state==='restart'&&pl&&pl.w<30&&count>5){mark('approach');send('left',true);}
if(pl&&state==='approach'&&pl.x<625){send('jump',true);mark('entry-jump');}
if(pl&&state==='entry-jump'&&pl.x<555){release();mark('entry-land');}
if(state==='entry-land'&&count-arrivalFrame>22){mark('entry-result');stop=true;}
if(missing===2&&count>25&&lastSeen){release();mark('missing-player');stop=true;}
