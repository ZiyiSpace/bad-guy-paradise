const saw=records.at(-1)?.sawPixels;
if(state==='start'&&pl&&pl.w<30&&pl.y>315){mark('approach-running-saw');send('right',true);}
if(state==='approach-running-saw'&&pl&&saw&&saw.x-pl.x-pl.w<72&&saw.x>pl.x){send('jump',true);mark('jumping-over-saw');}
if(state==='jumping-over-saw'&&pl?.x>saw?.x+saw?.w+12){send('jump',false);mark('saw-crossed');}
if(state==='saw-crossed'&&pl?.x>790){release();mark('door-approach');send('right',true);}
if(progress[options.stage||1]&&count>12){release();mark('next-stage-visible');stop=true;}
if(pl?.w>55&&state!=='start'){release();mark('death-particles');stop=true;}
if(missing>90&&count>20){release();mark('missing-player-unresolved');stop=true;}
