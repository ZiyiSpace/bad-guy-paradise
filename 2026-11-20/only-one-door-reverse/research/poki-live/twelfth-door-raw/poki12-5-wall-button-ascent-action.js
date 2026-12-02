if(state==='start'&&pl&&pl.w>=10&&pl.w<=14&&pl.h<32){mark('leg-0-right-low');send('jump',true);}
else if(state.startsWith('leg-')){
  const leg=Number(state.split('-')[1]),targets=[366,330,258,222,150,82];
  if(held.has('jump'))send('jump',false);
  else if(pl&&pl.w<28&&pl.y>=targets[leg]&&!(leg===5&&pl.x<28))send('jump',true);
  if(pl&&pl.w>=18&&pl.w<28&&lastSeen&&lastSeen.w>=18&&lastSeen.w<28){
    if(leg<5&&leg%2===0&&pl.x>870&&pl.x<lastSeen.x-2)mark('leg-'+(leg+1)+'-left');
    else if(leg<5&&leg%2===1&&pl.x<80&&pl.x>lastSeen.x+2)mark('leg-'+(leg+1)+'-right');
  }
  if(missing>150){release();mark('fifth-missing-or-map');stop=true;}
  if(count>150&&pl&&pl.w>500&&pl.h>250){release();mark('map-visible-candidate');stop=true;}
}
