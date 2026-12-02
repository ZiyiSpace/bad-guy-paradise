const saw=records.at(-1)?.sawPixels,prev=records.at(-2)?.sawPixels;
if(state==='start'&&count>20&&pl&&pl.w<30&&pl.y>315){mark('approach');send('right',true);}
if(state==='approach'&&pl?.x>=264){release();mark('wait-left-of-saw');}
if(state==='wait-left-of-saw'&&saw?.x>=394&&saw.x>=(prev?.x||0)){send('right',true);mark('run-to-right-turn');}
if(state==='run-to-right-turn'&&pl?.x>=298){send('jump',true);mark('jump-after-right-turn');}
if(state==='jump-after-right-turn'&&pl&&saw&&pl.x>saw.x+saw.w+12){send('jump',false);mark('saw-crossed');}
if(state==='saw-crossed'&&pl&&saw&&prev&&saw.x-prev.x>8&&pl.x-saw.x-saw.w<85){send('jump',true);mark('jump-over-rear-charge');}
if(state==='jump-over-rear-charge'&&pl&&saw&&saw.x>pl.x+pl.w+25){send('jump',false);mark('charge-passed-ahead');}
if((state==='saw-crossed'||state==='charge-passed-ahead')&&pl?.x>790){mark('door-approach');}
if(progress[options.stage]&&count>24){release();mark('next-stage-visible');stop=true;}
if(pl?.w>55&&state!=='start'){release();mark('death-particles');stop=true;}
if(missing>90&&count>20){release();mark('missing-player-unresolved');stop=true;}
