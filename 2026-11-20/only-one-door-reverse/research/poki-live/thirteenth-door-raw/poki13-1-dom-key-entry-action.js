if(count===1){send('space',true);mark('space-on-selected-door');}
if(count===5)send('space',false);
if(pl&&pl.w>=10&&pl.w<=14&&pl.h<32&&progress[0]){mark('thirteenth-first-ready');stop=true;}
if(count>=100){mark('map-or-entry-end');stop=true;}
