if(count===1)mark('inspect');
if(pl&&pl.w<30&&pl.h<40&&count>4){release();mark('stage-ready');stop=true;}
if(count>50){release();mark('inspect-end');stop=true;}
