if(state==='start'){capture('chapter-map-before-enter');send('enter',true);mark('enter');}
if(state==='enter'&&stateAge()>120){release();mark('observe');}
if(state==='observe'&&pl&&pl.w<45&&pl.h<60&&stateAge()>600){capture('next-door-initial');mark('initial');}
if(state==='initial'&&stateAge()>1600){capture('stable-initial');stop=true;}
if(state==='observe'&&stateAge()>7000){capture('entry-result');stop=true;}
