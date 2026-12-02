const saw=records.at(-1)?.sawPixels,prev=records.at(-2)?.sawPixels;
if(state==='start'&&count>20&&pl&&pl.w<30&&pl.y>315){mark('approach');send('right',true);}
if(state==='approach'&&pl&&saw){
  const dist=saw.x-pl.x-pl.w,dx=prev?saw.x-prev.x:0;
  if(dist>0&&((dx<0&&dist<65)||dist<24)){send('jump',true);mark('head-on-jump');}
}
if(state==='head-on-jump'&&pl&&saw&&pl.x>saw.x+saw.w+8){send('jump',false);mark('saw-crossed');}
if(state==='head-on-jump'&&pl?.y>=329&&stateAge()>500){send('jump',false);mark('approach');}
if(state==='saw-crossed'&&pl?.x>790){mark('door-approach');}
if(progress[options.stage]&&count>24){release();mark('next-stage-visible');stop=true;}
if(pl?.w>55&&state!=='start'){release();mark('death-particles');stop=true;}
if(missing>90&&count>20){release();mark('missing-player-unresolved');stop=true;}
