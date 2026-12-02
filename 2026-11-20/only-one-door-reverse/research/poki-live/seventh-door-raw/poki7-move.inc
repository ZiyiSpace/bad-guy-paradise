const go = async (direction,x,tag,jumping=false) => {
  await sendKeys('keydown',[direction]);
  if(jumping)await sendKeys('keydown',['jump']);
  let s;
  try {
    let lastX=null,stalled=0;
    for(let i=0;i<18;i++) {
      s=await fastShot(tag+'-'+i);
      const pl=s.players[0];
      if(!pl)break;
      if(lastX!==null&&Math.abs(pl.x-lastX)<5)stalled++;else stalled=0;
      lastX=pl.x;
      if(stalled>=5)break;
      if(direction==='right'?pl.x>=x:pl.x<=x)break;
    }
  } finally {
    await sendKeys('keyup',[direction]);
    if(jumping)await sendKeys('keyup',['jump']);
  }
  return s;
};
const framePulse=async(names,count)=>{
  await sendKeys('keydown',names);
  try {
    const r=await p.cdp('Runtime.evaluate',{
      contextId:executionContextId,awaitPromise:true,returnByValue:true,
      expression:`(async()=>{for(let n=0;n<${count};n++)await new Promise(r=>requestAnimationFrame(r));return true;})()`
    });
    if(r.exceptionDetails)throw Error(JSON.stringify(r.exceptionDetails));
  } finally {await sendKeys('keyup',names);}
};
