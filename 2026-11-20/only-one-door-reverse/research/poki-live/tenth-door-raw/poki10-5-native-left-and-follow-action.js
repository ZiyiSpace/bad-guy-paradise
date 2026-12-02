const rec=records.at(-1);
if(count===8){send('left',true);mark('move-door-left');}
if(state==='move-door-left'&&rec.doorPixels&&rec.doorPixels.x<670){release();mark('door-left-of-start');stop=true;}
if(pl&&pl.w>100){release();mark('visible-explosion');stop=true;}
