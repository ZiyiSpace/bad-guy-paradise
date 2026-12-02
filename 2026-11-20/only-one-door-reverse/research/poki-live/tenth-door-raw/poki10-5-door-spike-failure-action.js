const rec=records.at(-1),door=rec.doorPixels;
if(count===8){send('left',true);mark('drive-door-toward-spike');}
if(door&&door.x<622&&state==='drive-door-toward-spike')mark('door-nears-spike');
if(pl&&pl.w>100){release();mark('door-collision-explosion');stop=true;}
