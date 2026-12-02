if(state==='start'&&pl&&pl.w<30&&pl.y>230){mark('left-approach');send('right',true);}
if(state==='left-approach'&&pl?.x>=108){send('jump',true);mark('jump-first-gap');}
if(state==='jump-first-gap'&&pl?.x>=204){send('jump',false);mark('middle-platform');}
if(state==='middle-platform'&&pl?.x>=330){release();mark('pause-before-large-saw');}
if(state==='pause-before-large-saw'&&stateAge()>2400){mark('large-saw-paused-observation');stop=true;}
if(pl?.w>55&&state!=='start'){release();mark('death-particles');stop=true;}
