const task=await taskSpace(6),p=task.page('p1'),fs=await import('node:fs/promises');
const tree=(await p.cdp('Page.getFrameTree')).frameTree;
const frames=[];const collect=t=>{frames.push(t.frame);for(const c of t.childFrames||[])collect(c);};collect(tree);
const frame=frames.find(f=>f.url.includes('.gdn.poki.com/')&&f.url.includes('/index.html'));
const ctx=await p.cdp('Page.createIsolatedWorld',{frameId:frame.id,worldName:'visible-stair-input-controller'});
const result=await p.cdp('Runtime.evaluate',{contextId:ctx.executionContextId,awaitPromise:true,returnByValue:true,expression:`(async()=>{
  const source=document.querySelector('canvas'),copy=document.createElement('canvas');copy.width=960;copy.height=540;
  const context=copy.getContext('2d',{willReadFrequently:true}),records=[],held=new Set();
  const keys={left:['ArrowLeft','ArrowLeft',37],right:['ArrowRight','ArrowRight',39],jump:['ArrowUp','ArrowUp',38],space:['Space',' ',32]};
  const send=(name,down)=>{if(held.has(name)===down)return;down?held.add(name):held.delete(name);const [code,key,keyCode]=keys[name];source.dispatchEvent(new KeyboardEvent(down?'keydown':'keyup',{code,key,keyCode,which:keyCode,bubbles:true}));};
  const capture=()=>{context.drawImage(source,0,0,960,540);return context.getImageData(0,0,960,540).data;};
  const player=data=>{let minx=960,maxx=-1,miny=540,maxy=-1;for(let y=75;y<470;y++)for(let x=103;x<858;x++){const i=(y*960+x)*4;if(data[i]<45&&data[i+1]<45&&data[i+2]<45){minx=Math.min(minx,x);maxx=Math.max(maxx,x);miny=Math.min(miny,y);maxy=Math.max(maxy,y);}}if(maxx-minx>24||maxx<0||maxy-miny<17)return null;return{x:minx,y:miny,w:maxx-minx+1,h:maxy-miny+1};};
  let state='reset',frameNo=0,k=0,top=432,released=false,missing=0,done=false,last=null;
  const begin=performance.now();send('space',true);
  try{while(performance.now()-begin<11000){
    await new Promise(resolve=>requestAnimationFrame(resolve));frameNo++;
    const data=capture(),pl=player(data),ground=y=>pl&&pl.w<=14&&pl.h>=27&&Math.abs(pl.y-(y-29))<=3;
    const log=tag=>records.push({tag,at:performance.now()-begin,player:pl,top,k,png:copy.toDataURL('image/png')});
    if(frameNo===2)send('space',false);
    if(frameNo%10===0)log(state+'-frame-'+frameNo);
    if(state==='reset'&&ground(top)&&pl.x<260){log('spawn');send('right',true);state='approach';}
    else if(state==='approach'&&pl&&pl.x>=260+72*k){send('jump',true);released=false;state='jump';log('takeoff-'+k);}
    else if(state==='jump'&&pl){
      if(!released&&pl.y<top-62){send('jump',false);released=true;}
      if(released&&ground(top-36)){top-=36;k++;log('land-'+k);if(k===6){send('right',false);state='lift-wait';}else state=k===8?'door':'approach';}
    }
    else if(state==='lift-wait'&&ground(144)){send('right',true);send('jump',true);state='lift-exit';log('lift-exit-takeoff');}
    else if(state==='lift-exit'&&pl&&pl.x>785){send('jump',false);state='door';}
    else if(state==='door'&&!pl){send('right',false);log('door-animation');done=true;break;}
    if(pl){last=pl;missing=0;}else if(state!=='reset'&&state!=='door'&&++missing>18){log('failure');break;}
  }}finally{for(const name of [...held])send(name,false);}
  return{done,state,k,top,frameNo,last,records};
})()`});
if(result.exceptionDetails)throw Error(JSON.stringify(result.exceptionDetails));
const value=result.result.value;
for(let i=0;i<value.records.length;i++){const r=value.records[i],out='/tmp/poki6-5-controller-'+String(i).padStart(3,'0')+'.png';await fs.writeFile(out,Buffer.from(r.png.split(',')[1],'base64'));delete r.png;r.file=out;}
await fs.writeFile('/tmp/poki6-5-controller-route.json',JSON.stringify(value,null,2));
console.log({...value,records:value.records.length});
