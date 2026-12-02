await wait(400);
await batch(['space'],50);
await wait(500);
await fastShot('poki6-2-complete-reset');
await batch(['left'],100);
let prior=Infinity, s;
for(let i=0;i<45;i++){
  s=await fastShot('poki6-2-complete-wait-'+i);
  const pl=s.players[0];
  if(!pl)throw Error('No rider while waiting');
  if(pl.x>prior+2&&pl.x<450)break;
  prior=pl.x;
  await wait(80);
}
for(let j=0;j<4;j++){
  if(j>0){
    for(let k=0;k<10;k++){
      s=await fastShot('poki6-2-complete-edge-'+j+'-'+k);
      const pl=s.players[0];
      if(!pl)throw Error('No player on landing');
      const span=s.solids[362].find(([a,b])=>a<=pl.x+6&&b>pl.x+6);
      if(!span)throw Error('No surface beneath player');
      console.log({span,offset:pl.x-span[0]});
      if(span[0]===0){
        await batch(['left'],600);
        await wait(500);
        await fastShot('poki6-2-complete-door');
        await fs.writeFile('/tmp/poki6-2-complete-route.json',JSON.stringify(shotRecords,null,2));
        return;
      }
      if(pl.x-span[0]<5)break;
      await batch(['left'],Math.min(90,Math.max(20,(pl.x-span[0]-2)*4)));
    }
  }
  await sendKeys('keydown',['left','jump']);
  try{
    for(let i=0;i<12;i++){
      s=await fastShot('poki6-2-complete-jump-'+j+'-'+i);
      if(!s.players.length)throw Error('Player missing during jump');
      if(i>2&&s.players[0].y>=328)break;
    }
  }finally{await sendKeys('keyup',['left','jump']);}
}
await fs.writeFile('/tmp/poki6-2-complete-route.json',JSON.stringify(shotRecords,null,2));
