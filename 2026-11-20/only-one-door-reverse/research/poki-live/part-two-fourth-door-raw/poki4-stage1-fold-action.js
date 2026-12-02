if(state==='start'){send('retry',true);mark('reset');}
else if(state==='reset'&&stateAge()>80){send('retry',false);mark('settle');}
else if(state==='settle'&&stateAge()>450&&pl){capture('initial');send('right',true);mark('outbound');}
else if(state==='outbound'&&pl&&pl.x>=576){capture('turn-at-door-swap');send('right',false);send('left',true);mark('fold-left');}
if(count%12===0&&['outbound','fold-left'].includes(state)){
 const dir=state==='outbound'?'right':'left';send(dir,false);send(dir,true);
}
if(state==='fold-left'&&pl&&pl.x<75){capture('approach-new-left-door');mark('door-arrival');send('left',false);}
if(state==='door-arrival'&&stateAge()>1100){capture('stable-successor');stop=true;}
