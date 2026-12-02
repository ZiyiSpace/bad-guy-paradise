if(count===1){send('jump',true);mark('jump-from-right-ceiling');}
if(count===5)send('jump',false);
if(count%10===0)images.push({state:'drop-'+count,pixels:ctx.getImageData(0,0,960,540)});
if(pl&&pl.w<25&&pl.h>20&&progress[1]){release();mark('second-ready');stop=true;}
if(count===90){release();mark('drop-end');stop=true;}
