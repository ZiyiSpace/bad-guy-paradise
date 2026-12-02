const saw=records.at(-1)?.sawPixels;
if(state==='start'&&count>20&&pl&&pl.w<30&&pl.y>230){mark('left-approach');send('right',true);}
if(state==='left-approach'&&pl?.x>=108){send('jump',true);mark('jump-first-gap');}
if(state==='jump-first-gap'&&pl?.x>=204){send('jump',false);mark('middle-platform');}
if(state==='middle-platform'&&pl?.x>=328){release();mark('wait-for-shrink');}
if(state==='wait-for-shrink'&&saw?.w<40){send('right',true);mark('approach-small-saw');}
if(state==='approach-small-saw'&&pl?.x>=427){send('jump',true);mark('jump-small-saw');}
if(state==='jump-small-saw'&&pl?.x>=530){send('jump',false);mark('saw-crossed');}
if(state==='saw-crossed'&&pl?.x>=757){send('jump',true);mark('jump-exit-gap');}
if(state==='jump-exit-gap'&&pl?.x>=841){release();mark('door-approach');send('right',true);}
if(progress[3]&&count>24){release();mark('next-stage-visible');stop=true;}
if(pl?.w>55&&progress[2]&&state!=='start'){release();mark('death-particles');stop=true;}
if(missing>180&&count>20){release();mark('missing-player-unresolved');stop=true;}
