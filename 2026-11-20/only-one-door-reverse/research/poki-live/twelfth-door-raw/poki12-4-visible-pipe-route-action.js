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
  const next=pl&&pipes.find(p=>p.x+36>pl.x+2),gap=next?.gap;
  const target=gap?gap[1]-36:265;
  if(held.has('jump'))send('jump',false);
  else if(pl&&pl.w<28&&pl.y>=target&&pl.x<897)send('jump',true);
  const index=next?pipes.indexOf(next):7;
  if(pl&&pl.w<28&&!images.some(i=>i.state==='pipe-'+index))
    images.push({state:'pipe-'+index,pixels:ctx.getImageData(0,0,960,540)});
  if(progress[4]&&pl&&pl.w<28){release();mark('fifth-stage-visible');stop=true;}
  if(missing>150){release();mark('fourth-missing');stop=true;}
}
