if(state==='start'){send('retry',true);mark('reset');}
else if(state==='reset'&&stateAge()>80){send('retry',false);mark('settle');}
else if(state==='settle'&&stateAge()>450&&pl){capture('initial');send('right',true);mark('run');}
else if(state==='run'&&pl&&pl.x>=90){send('jump',true);mark('first-hop');capture(state);}
else if(state==='first-hop'&&stateAge()>400){send('jump',false);mark('middle');}
else if(state==='middle'&&pl&&pl.x>=555){send('jump',true);mark('last-hop');capture(state);}
else if(state==='last-hop'&&stateAge()>450){send('jump',false);mark('third-run');}
else if(state==='third-run'&&pl&&pl.x>=804){send('jump',true);mark('third-hop');capture(state);}
else if(state==='third-hop'&&stateAge()>450){send('jump',false);mark('finish');}
if(count%12===0&&!['start','reset','settle','successor'].includes(state)){send('right',false);send('right',true);}
if(state==='finish'&&pl&&pl.x>900){release();mark('successor');capture('at-door');}
if(state==='successor'&&stateAge()>1800){capture('stable-successor');stop=true;}
if(pl&&pl.y>510){capture('fall');release();stop=true;}
