if(count===1)mark('start-observation');
if(pl&&pl.w>=10&&pl.w<25&&pl.h>=24&&count>5){mark('next-stage-ready');stop=true;}
if(count>130){mark('observation-end');stop=true;}
