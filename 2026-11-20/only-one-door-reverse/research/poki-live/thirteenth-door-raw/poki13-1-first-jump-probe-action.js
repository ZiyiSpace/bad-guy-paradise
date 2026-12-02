if(count===1){send('right',true);mark('restart-key');}
if(count===2)send('right',false);
if(state==='restart-key'&&count>8&&pl&&pl.x<75&&pl.y>325&&pl.y<335&&pl.w<25){mark('ready');send('right',true);}
if(state==='ready'&&pl&&pl.x>=98){send('jump',true);mark('first-jump');}
if(state==='first-jump'&&count-arrivalFrame===4)send('jump',false);
if(count%5===0&&count>15)images.push({state:'frame-'+count,pixels:ctx.getImageData(0,0,960,540)});
if(count===100){release();mark('probe-end');stop=true;}
