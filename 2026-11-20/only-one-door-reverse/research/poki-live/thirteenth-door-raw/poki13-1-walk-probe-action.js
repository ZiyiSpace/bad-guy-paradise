if(count===1){mark('initial');send('right',true);}
if(count%5===0&&count<=55)mark('walk-'+count);
if(count===70){release();mark('walk-end');stop=true;}
