const actor=pl&&pl.w<30&&pl.h>=18&&pl.h<=36;
if(state==='start'){release();capture('safe-platform');send('right',true);mark('to-gap');}
else if(state==='to-gap'&&actor&&pl.x>=714){release();capture('inside-gap');mark('drop');}
else if(state==='drop'&&actor&&pl.y>=327){capture('lower-landed');send('right',true);mark('to-exit-wall');}
else if(state==='to-exit-wall'&&stateAge()>800){release();capture('exit-wall-contact');stop=true;}
if(['to-gap','to-exit-wall'].includes(state)){held.delete('right');send('right',true);}
if(pl&&pl.w>45){release();capture('death-effect');stop=true;}
