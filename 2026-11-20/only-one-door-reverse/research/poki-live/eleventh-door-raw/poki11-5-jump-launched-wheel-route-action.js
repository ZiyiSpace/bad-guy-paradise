const masks=records.at(-1)?.regions,wheel=masks?.[0],roomWheel=masks?.[1];
if(state==='start'&&count>20&&pl&&pl.w<30&&pl.y===115&&progress[4]){mark('approach-edge');send('right',true);}
if(state==='approach-edge'&&pl?.x>=178){release();send('jump',true);mark('launch-wheel');}
if(state==='launch-wheel'&&count-arrivalFrame>17){send('jump',false);mark('wait-for-wheel');}
if(state==='wait-for-wheel'&&wheel?.cx>=112){send('jump',true);mark('jump-onto-wheel');}
if(state==='jump-onto-wheel'&&count-arrivalFrame>17){send('jump',false);mark('ride-wheel');}
if(state==='ride-wheel'&&roomWheel?.cx>685&&roomWheel?.cy<240){mark('wheel-turns-down-right');}
if((state==='ride-wheel'||state==='wheel-turns-down-right')&&roomWheel?.cx>685&&roomWheel?.cy>350){send('right',true);mark('leave-wheel-at-right-bottom');}
if(state==='leave-wheel-at-right-bottom'){send('right',true);if(pl?.x>=831&&pl?.y>365){mark('door-approach');}}
if(state==='door-approach'&&pl?.x>=856){release();mark('exit-contact');}
if(state==='exit-contact'&&count-arrivalFrame>160){mark('after-exit-visible-state');stop=true;}
if(pl?.w>55&&progress[4]&&state!=='start'){release();mark('death-particles');stop=true;}
if(missing>170&&count>20){release();mark('missing-player-unresolved');stop=true;}
