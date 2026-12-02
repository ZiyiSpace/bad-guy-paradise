const pipes=[174,282,390,498,606,714,822].map(x=>{
  let runs=[],start=null;
  for(let j=1;j<539;j++){
    const n=(j*960+x+18)*4,solid=d[n]===98&&d[n+1]===76&&d[n+2]===64;
    if(!solid&&start===null)start=j;
    if(solid&&start!==null){if(j-start>40)runs.push([start,j]);start=null;}
  }
  return {x,gap:runs[0]};
});
records.at(-1).pipes=pipes;
if(state==='start'&&pl&&pl.w>=10&&pl.w<=14&&pl.h<32){mark('pipes-flight-start');send('jump',true);}
else if(state!=='start'){
  const returning=state==='pipes-return-left';
  const next=pl&&(returning?[...pipes].reverse().find(p=>p.x<pl.x+18):pipes.find(p=>p.x+36>pl.x+2)),gap=next?.gap;
  const target=gap?gap[1]-36:265;
  if(held.has('jump'))send('jump',false);
  else if(pl&&pl.w<28&&pl.y>=target&&
    !(returning&&pl.x<50))send('jump',true);
  if(!returning&&pl&&pl.w>=18&&pl.w<28&&lastSeen&&lastSeen.w>=18&&
     lastSeen.w<28&&pl.x>860&&pl.x<lastSeen.x-2)mark('pipes-return-left');
  const index=next?pipes.indexOf(next):7;
  const shot=(returning?'return-pipe-':'pipe-')+index;
  if(pl&&pl.w<28&&!images.some(i=>i.state===shot))
    images.push({state:shot,pixels:ctx.getImageData(0,0,960,540)});
  if(progress[4]&&pl&&pl.w<28){release();mark('fifth-stage-visible');stop=true;}
  if(missing>150){release();mark('fourth-missing');stop=true;}
}
