if(state==='start'&&pl&&pl.w<30){mark('approach-small-saw');send('right',true);}
if(state==='approach-small-saw'&&pl?.x>=427){send('jump',true);mark('jump-small-saw');}
if(state==='jump-small-saw'&&pl?.x>=526){send('jump',false);mark('saw-crossed');}
if(state==='saw-crossed'&&pl?.x>=610){release();mark('paused-after-saw');}
if(state==='paused-after-saw'&&stateAge()>1200){mark('post-crossing-observed');stop=true;}
if(pl?.w>55&&state!=='start'){release();mark('death-particles');stop=true;}
