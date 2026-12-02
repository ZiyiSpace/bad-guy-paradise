if(state==='start'){capture('initial');send('right',true);mark('straight');}
if(count%12===0){send('right',false);send('right',true);}
if(pl&&pl.y>510){capture('fell');release();mark('fall-observed');stop=true;}
