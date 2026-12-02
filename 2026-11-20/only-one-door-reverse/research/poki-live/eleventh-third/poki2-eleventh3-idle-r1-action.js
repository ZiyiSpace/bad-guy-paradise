if(state==='start'){release();mark('idle');capture('initial');}
if(count%12===0)capture('idle-'+count);
