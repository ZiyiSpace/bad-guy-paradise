const masks=records.at(-1)?.regions,wheel=masks?.[0],top=masks?.[1],bottom=masks?.[5],prevTop=records.at(-2)?.regions?.[1];
if(state==='start'&&count>20&&pl&&pl.w<30&&pl.y===115&&progress[4]){mark('approach-edge');send('right',true);}
if(state==='approach-edge'&&pl?.x>=178){release();mark('wait-for-wheel');}
if(state==='wait-for-wheel'&&wheel?.cx>=112){send('jump',true);mark('jump-onto-wheel');}
if(state==='jump-onto-wheel'&&count-arrivalFrame>17){send('jump',false);mark('ride-upper-wheel');}
if(state==='ride-upper-wheel'&&pl&&top&&prevTop&&top.cx<prevTop.cx&&bottom&&pl.x>350&&pl.x-bottom.cx>60&&pl.x-bottom.cx<110){send('right',true);mark('step-off-returning-wheel');}
if(state==='step-off-returning-wheel'&&count-arrivalFrame>=3){send('right',false);mark('drop-to-lower-wheel');}
if(state==='drop-to-lower-wheel'&&pl&&lastSeen&&pl.y>=381&&pl.y<=388&&Math.abs(pl.y-lastSeen.y)<=2){mark('landed-on-lower-wheel');}
if(state==='landed-on-lower-wheel'&&pl?.x>=795){send('right',true);mark('lower-exit-approach');}
if(state==='lower-exit-approach'&&pl?.x>=856){release();mark('exit-contact');}
if(state==='exit-contact'&&count-arrivalFrame>160){mark('after-exit-visible-state');stop=true;}
if(pl?.w>55&&progress[4]&&state!=='start'){release();mark('death-particles');stop=true;}
if(missing>170&&count>20){release();mark('missing-player-unresolved');stop=true;}
