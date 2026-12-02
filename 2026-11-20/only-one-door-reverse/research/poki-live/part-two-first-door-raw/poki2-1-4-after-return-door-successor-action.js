if(state==='start'){capture('initial');mark('observe');}
if(state==='observe'&&pl&&pl.w<30&&pl.x<200){capture('successor');mark('successor');stop=true;}
