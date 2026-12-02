await batch(['space'],50);
await wait(500);
await stepRightTo(330,'poki6-3-stack-approach','right');
let s;
await sendKeys('keydown',['right','jump']);
try{
  for(let i=0;i<15;i++){
    s=await fastShot('poki6-3-stack-enter-'+i);
    if(!s.players.length)throw Error('No player during entry');
    if(s.players[0].x>=465)break;
  }
}finally{await sendKeys('keyup',['right','jump']);}
let top=432;
const groundedAt=(pl,y)=>pl&&pl.w<=12&&Math.abs(pl.y-(y-29))<3;
for(let k=0;k<5;k++){
  for(let i=0;i<8&&!groundedAt(s.players[0],top);i++){
    s=await fastShot('poki6-3-stack-ground-'+k+'-'+i);
  }
  if(!groundedAt(s.players[0],top))throw Error('No stable ground before stack jump');
  const nextRow=top-34;
  for(let i=0;i<35;i++){
    const pl=s.players[0];
    if(!pl)throw Error('Player missing before incoming slab');
    const entering=(s.solids[nextRow]||[]).some(([a,b])=>
      a<603&&b>357&&(a===0?pl.x-b:a-(pl.x+8))<=100);
    if(entering)break;
    if(pl.x<468)await batch(['right'],50);
    else if(pl.x>486)await batch(['left'],50);
    s=await fastShot('poki6-3-stack-arrival-'+k+'-'+i);
  }
  await sendKeys('keydown',k===4?['jump','right']:['jump']);
  let released=false,landed=false,shifted=false;
  try{
    for(let i=0;i<12;i++){
      s=await fastShot('poki6-3-stack-jump-'+k+'-'+i);
      const pl=s.players[0];
      if(!pl)throw Error('Player missing during stack jump');
      if(k===4&&!shifted&&pl.x>=506){
        await sendKeys('keyup',['right']);
        shifted=true;
      }
      if(!released&&pl.y<top-62){
        await sendKeys('keyup',['jump']);
        released=true;
      }
      if(i>2&&groundedAt(pl,top-36)){
        top-=36;landed=true;break;
      }
    }
  }finally{await sendKeys('keyup',['jump','right']);}
  if(!landed)throw Error('Did not reach the next slab');
}
await batch(['right','jump'],500);
await batch(['right'],700);
await wait(500);
await fastShot('poki6-3-stack-exit');
