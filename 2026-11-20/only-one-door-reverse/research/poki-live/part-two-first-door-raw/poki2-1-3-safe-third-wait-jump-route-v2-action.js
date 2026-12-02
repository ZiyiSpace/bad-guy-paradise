if(state==='start'){send('retry',true);mark('ready');}
if(state==='ready'&&count>=arrivalFrame+3){release();mark('prepare');}
if(state==='prepare'&&pl&&pl.w<30&&pl.y>390){capture('initial');send('right',true);mark('first-pair');}
if(state==='first-pair'&&pl&&pl.x>=270){release();capture('wait-before-even336');mark('wait-even336');}
const before=records.slice(0,-1).findLast(r=>r.circles);
const rising=i=>before?.circles[i]&&circles[i].bottom<before.circles[i].bottom;
if(state==='wait-even336'&&circles[1].bottom<=300&&rising(1)){send('right',true);capture('cross-second-pair');mark('second-pair');}
if(state==='second-pair'&&pl&&pl.x>=450){release();capture('wait-before-odd552');mark('wait-odd552');}
if(state==='wait-odd552'&&circles[4].bottom<=300&&rising(4)){send('right',true);capture('cross-third-pair');mark('third-pair');}
if(state==='third-pair'&&pl&&pl.x>=552){release();capture('wait-before-even624');mark('wait-even624');}
if(state==='wait-even624'&&circles[5].bottom<=300&&rising(5)){send('right',true);capture('cross-last-pair');mark('last-pair');}
if(state==='last-pair'&&pl&&pl.x>=624){send('jump',true);capture('late-pit-jump');mark('jump-last-pit');}
if(state==='jump-last-pit'&&stateAge()>230){send('jump',false);mark('run-door');}
if(['first-pair','wait-even336','second-pair','wait-odd552','third-pair','wait-even624','last-pair','jump-last-pit','run-door'].includes(state)){
if(floorGaps.length&&!images.some(i=>i.state==='floor-opening'))capture('floor-opening');
if(pl&&pl.w>60){release();capture('collision');mark('death');stop=true;}
if(!pl){release();capture('player-disappeared');mark(lastSeen&&lastSeen.x>800?'transition':'death');if(state==='death')stop=true;}
}
if(state==='transition'&&progress[3]&&pl&&pl.w<30){capture('fourth-stage');mark('successor');stop=true;}
