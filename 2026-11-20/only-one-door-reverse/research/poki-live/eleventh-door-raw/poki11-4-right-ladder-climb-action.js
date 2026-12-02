if(state==='start'&&pl&&pl.w<30){mark('approach-right-ladder');send('right',true);}
if(state==='approach-right-ladder'&&pl?.x>=535){release();mark('ladder-ready');}
if(state==='ladder-ready'){steer(545);if(count-arrivalFrame>3){options.jumpOrigin=pl?.y;send('jump',true);mark('ladder-jump');}}
if(state==='ladder-jump'){steer(545);
if(pl&&lastSeen&&count-arrivalFrame>9&&pl.y<options.jumpOrigin-22&&Math.abs(pl.y-lastSeen.y)<2){send('jump',false);mark('ladder-ready');}
if(pl?.y<264&&count-arrivalFrame>9){send('jump',false);send('right',false);send('left',true);mark('middle-left');}}
if(state==='middle-left'&&pl?.x<=300){release();mark('middle-before-second-ladder');stop=true;}
if(pl?.w>55&&progress[3]&&state!=='start'){release();mark('death-particles');stop=true;}
