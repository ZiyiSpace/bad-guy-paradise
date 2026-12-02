const task=await taskSpace(6),p=task.page('p1'),fs=await import('node:fs/promises');
const frames=[];
const collect=t=>{frames.push(t.frame);for(const c of t.childFrames||[])collect(c);};
collect((await p.cdp('Page.getFrameTree')).frameTree);
const frame=frames.find(f=>f.url.includes('.gdn.poki.com/')&&f.url.includes('/index.html'));
const {executionContextId}=await p.cdp('Page.createIsolatedWorld',{frameId:frame.id,worldName:'spring-route-visible-pixels'});
const response=await p.cdp('Runtime.evaluate',{contextId:executionContextId,awaitPromise:true,returnByValue:true,expression:`(async()=>{
  const source=document.querySelector('canvas'),copy=document.createElement('canvas');
  copy.width=960;copy.height=540;
  const ctx=copy.getContext('2d',{willReadFrequently:true}),held=new Set(),records=[];
  const keys={left:['ArrowLeft','ArrowLeft',37],right:['ArrowRight','ArrowRight',39],jump:['ArrowUp','ArrowUp',38],space:['Space',' ',32]};
  const send=(name,down)=>{if(held.has(name)===down)return;down?held.add(name):held.delete(name);const [code,key,keyCode]=keys[name];source.dispatchEvent(new KeyboardEvent(down?'keydown':'keyup',{code,key,keyCode,which:keyCode,bubbles:true}));};
  const player=()=>{
    ctx.drawImage(source,0,0,960,540);const d=ctx.getImageData(0,0,960,540).data;
    let x=960,right=-1,y=540,bottom=-1;
    for(let b=100;b<539;b++)for(let a=30;a<930;a++){const n=(b*960+a)*4;if(d[n]<45&&d[n+1]<45&&d[n+2]<45){x=Math.min(x,a);right=Math.max(right,a);y=Math.min(y,b);bottom=Math.max(bottom,b);}}
    return right<0||right-x>22||bottom-y<17?null:{x,y,w:right-x+1,h:bottom-y+1};
  };
  let state='spawn',frameNo=0,jumpFrame=-100,missing=0,previous=null,landed=false,done=false;
  const begin=performance.now();
  const log=(tag,pl)=>records.push({tag,at:performance.now()-begin,player:pl,png:copy.toDataURL('image/png')});
  try{while(performance.now()-begin<11500){
    await new Promise(r=>requestAnimationFrame(r));frameNo++;
    const pl=player();
    if(frameNo%(state==='exit'?6:24)===0)log(state+'-'+frameNo,pl);
    if(frameNo-jumpFrame===3)send('jump',false);
    if(state==='spawn'&&pl&&pl.x<120&&pl.y>285){log('spawn',pl);send('right',true);state='first';}
    else if(state==='first'&&pl&&pl.x>=392&&pl.y>=291){send('jump',true);jumpFrame=frameNo;state='second';log('jump-empty-second',pl);}
    else if(state==='second'&&pl&&pl.x>=618){send('right',false);state='third-bounce';log('third-pit',pl);}
    else if(state==='third-bounce'&&pl&&pl.y<248){send('left',true);state='return';log('return-at-apex',pl);}
    else if(state==='return'&&pl&&pl.x<=590){send('left',false);state='raised';log('wait-raised-spring',pl);}
    else if(state==='raised'&&pl&&pl.y>=260){send('right',true);state='exit';log('accelerate-before-spring-contact',pl);}
    else if(state==='exit'&&!pl){send('right',false);state='transition';log('door-or-death',pl);}
    else if(state==='transition'&&pl){done=true;log('next-stage',pl);break;}
    if(pl){previous=pl;missing=0;}else if(state!=='spawn'&&++missing>45){log('failure',null);break;}
  }}finally{for(const name of [...held])send(name,false);}
  return{done,state,frameNo,records};
})()`});
if(response.exceptionDetails)throw Error(JSON.stringify(response.exceptionDetails));
const value=response.result.value,stamp=Date.now();
for(let i=0;i<value.records.length;i++){const r=value.records[i],out='/tmp/poki7-2-controller-'+stamp+'-'+i+'.png';await fs.writeFile(out,Buffer.from(r.png.split(',')[1],'base64'));delete r.png;r.file=out;}
await fs.writeFile('/tmp/poki7-2-controller-'+stamp+'.json',JSON.stringify(value,null,2));
console.log(value);
