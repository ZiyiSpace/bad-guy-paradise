if(state==='start'){capture('initial');send('right',true);mark('straight');}
if(count%12===0){send('right',false);send('right',true);}
if(prompt>30){release();mark('death-prompt');capture(state);stop=true;}
if(pl&&pl.y>480){capture('fell-below-floor');}
