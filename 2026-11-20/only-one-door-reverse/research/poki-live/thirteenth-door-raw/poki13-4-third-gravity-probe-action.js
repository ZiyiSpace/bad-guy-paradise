if(count===1){send('jump',true);mark('third-flip');}
if(count===5)send('jump',false);
if(count%5===0)images.push({state:'frame-'+count,pixels:ctx.getImageData(0,0,960,540)});
if(count===25){release();mark('third-probe-end');stop=true;}
