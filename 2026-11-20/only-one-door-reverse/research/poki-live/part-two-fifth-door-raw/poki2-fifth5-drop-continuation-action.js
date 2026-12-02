const support=coloredObjects.find(o=>o.x>=560&&o.x<=615&&o.w>=30&&o.w<=39&&o.h===36&&o.y===108);
if(state==='start'){capture('before-withdrawal');send('left',true);mark('withdraw-support');}
else if(state==='withdraw-support'&&support&&support.x<=570){release();capture('withdrawn-one-cell');mark('fall');}
else if(state==='fall'&&pl&&pl.x>=606&&pl.x<=633&&pl.y>=336&&pl.w<=18&&pl.h<=36){capture('near-door');mark('door-entry');}
else if(state==='door-entry'&&stateAge()>1800){capture('after-door');stop=true;}
else if(state==='fall'&&stateAge()>2800){capture('fall-result');stop=true;}
