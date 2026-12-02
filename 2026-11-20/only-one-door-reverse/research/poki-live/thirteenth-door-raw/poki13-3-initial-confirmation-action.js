if(count===1)mark('restart-observation');
if(!pl||pl.w>25||pl.h<20)send('right',true);
else release();
if(pl&&pl.x<80&&pl.w>=10&&pl.w<25&&pl.h>25&&pl.y>350&&pl.y<405&&count>10){mark('third-ready');stop=true;}
if(count===100){release();mark('observation-end');stop=true;}
