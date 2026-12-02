if(state==='start'){capture('continuation-start');send('jump',true);mark('up-third');}
else if(state==='up-third'&&pl&&pl.w<=12&&pl.y<=228){release();capture('upper-horizontal');send('left',true);mark('left-second');}
else if(state==='left-second'&&pl&&pl.w<=12&&pl.x<=408){release();capture('upper-left-turn');send('jump',true);mark('up-fourth');}
else if(state==='up-fourth'&&pl&&pl.w<=12&&pl.y<=156){release();capture('upper-left-room');stop=true;}
