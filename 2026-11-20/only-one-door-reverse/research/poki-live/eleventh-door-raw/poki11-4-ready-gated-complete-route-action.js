if(state==='start'&&count>20&&pl&&pl.w<30&&pl.x<140&&pl.y<80&&progress[3]){mark('enter-shaft-to-right');send('right',true);}
if(state==='enter-shaft-to-right'&&pl?.x>=190){release();mark('upper-right-side');}
if((state==='enter-shaft-to-right'||state==='upper-right-side')&&pl?.y>=204){send('right',false);send('left',true);mark('switch-to-lower-left');}
if(state==='switch-to-lower-left'&&pl?.x<=145){release();mark('lower-left-side');}
if(state==='lower-left-side'&&pl?.y>=400){send('right',true);mark('approach-right-ladder');}
if(state==='approach-right-ladder'&&pl?.x>=535){release();mark('right-ladder-ready');}
if(state==='right-ladder-ready'){steer(545);if(count-arrivalFrame>3){options.jumpOrigin=pl?.y;send('jump',true);mark('right-ladder-jump');}}
if(state==='right-ladder-jump'){steer(545);
if(pl?.y<264&&count-arrivalFrame>7){send('jump',false);send('right',false);send('left',true);mark('middle-left');}
else if(pl&&lastSeen&&count-arrivalFrame>9&&pl.y<options.jumpOrigin-22&&Math.abs(pl.y-lastSeen.y)<2){send('jump',false);mark('right-ladder-ready');}}
if(state==='middle-left'&&pl?.x<=271){release();mark('left-ladder-ready');}
if(state==='left-ladder-ready'){steer(258);if(count-arrivalFrame>3){options.jumpOrigin=pl?.y;send('jump',true);mark('left-ladder-jump');}}
if(state==='left-ladder-jump'){steer(258);
if(pl?.y<120&&count-arrivalFrame>7){send('jump',false);send('left',false);send('right',true);mark('upper-right');}
else if(pl&&lastSeen&&count-arrivalFrame>9&&pl.y<options.jumpOrigin-22&&Math.abs(pl.y-lastSeen.y)<2){send('jump',false);mark('left-ladder-ready');}}
if(state==='upper-right'&&pl?.x>=650&&pl?.y>=400){send('jump',true);mark('jump-last-floor-saw');}
if(state==='jump-last-floor-saw'&&pl?.x>=760){send('jump',false);mark('exit-room');}
if(state==='exit-room'&&pl?.x>=850){release();mark('door-approach');send('right',true);}
if(progress[4]&&count>24){release();mark('next-stage-visible');stop=true;}
if(pl?.w>55&&progress[3]&&state!=='start'){release();mark('death-particles');stop=true;}
if(missing>200&&count>20){release();mark('missing-player-unresolved');stop=true;}
