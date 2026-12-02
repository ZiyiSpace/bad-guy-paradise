if(state==='start'&&pl&&pl.w>=10&&pl.w<=14&&pl.h<32){mark('leg-0-right-low');send('jump',true);}
else if(state.startsWith('leg-')){
  const leg=Number(state.split('-')[1]),targets=[366,330,258,222,114,82];
  const side=leg%2===0?920:40,runs=[];let startY=null;
  for(let j=leg%2===0?40:145;j<450;j++){
    const n=(j*960+side)*4,solid=d[n]===98&&d[n+1]===76&&d[n+2]===64;
    if(solid&&startY===null)startY=j;
    if(!solid&&startY!==null){if(j-startY>=8&&j-startY<35)runs.push([startY,j]);startY=null;}
  }
  const button=runs[0],target=leg===5?82:button?(button[0]+button[1])/2-12:targets[leg];
  records.at(-1).button={leg,side,runs,target};
  if(held.has('jump'))send('jump',false);
  else if(pl&&pl.w<28&&pl.y>=target&&!(leg===5&&pl.x<28))send('jump',true);
  if(pl&&pl.w>=18&&pl.w<28&&lastSeen&&lastSeen.w>=18&&lastSeen.w<28){
    if(leg<5&&leg%2===0&&pl.x>870&&pl.x<lastSeen.x-2)mark('leg-'+(leg+1)+'-left');
    else if(leg<5&&leg%2===1&&pl.x<80&&pl.x>lastSeen.x+2)mark('leg-'+(leg+1)+'-right');
  }
  if(missing>150){release();mark('fifth-missing-or-map');stop=true;}
  if(count>150&&pl&&pl.w>500&&pl.h>250){release();mark('map-visible-candidate');stop=true;}
}
