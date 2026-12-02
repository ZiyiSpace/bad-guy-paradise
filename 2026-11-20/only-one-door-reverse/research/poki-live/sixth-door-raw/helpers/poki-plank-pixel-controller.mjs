const task=await taskSpace(6),p=task.page('p1'),fs=await import('node:fs/promises');
const tree=(await p.cdp('Page.getFrameTree')).frameTree;
const frames=[];const collect=t=>{frames.push(t.frame);for(const c of t.childFrames||[])collect(c);};collect(tree);
const frame=frames.find(f=>f.url.includes('.gdn.poki.com/')&&f.url.includes('/index.html'));
const ctx=await p.cdp('Page.createIsolatedWorld',{frameId:frame.id,worldName:'visible-plank-input-controller'});
const result=await p.cdp('Runtime.evaluate',{contextId:ctx.executionContextId,awaitPromise:true,returnByValue:true,expression:`(async()=>{
  const source=document.querySelector('canvas'),copy=document.createElement('canvas');copy.width=960;copy.height=540;
  const context=copy.getContext('2d',{willReadFrequently:true}),records=[],held=new Set();
  const keys={left:['ArrowLeft','ArrowLeft',37],right:['ArrowRight','ArrowRight',39],jump:['ArrowUp','ArrowUp',38],space:['Space',' ',32]};
  const send=(name,down)=>{if(held.has(name)===down)return;down?held.add(name):held.delete(name);const [code,key,keyCode]=keys[name];source.dispatchEvent(new KeyboardEvent(down?'keydown':'keyup',{code,key,keyCode,which:keyCode,bubbles:true}));};
  const capture=()=>{context.drawImage(source,0,0,960,540);return context.getImageData(0,0,960,540).data;};
  const player=data=>{let minx=960,maxx=-1,miny=540,maxy=-1;for(let y=150;y<465;y++)for(let x=103;x<858;x++){const i=(y*960+x)*4;if(data[i]<45&&data[i+1]<45&&data[i+2]<45){minx=Math.min(minx,x);maxx=Math.max(maxx,x);miny=Math.min(miny,y);maxy=Math.max(maxy,y);}}if(maxx-minx>22||maxx<0||maxy-miny<17)return null;return{x:minx,y:miny,w:maxx-minx+1,h:maxy-miny+1};};
  const visible=(data,x)=>{let n=0;for(let a=x;a<x+36;a++){const i=(254*960+a)*4;if(data[i]>150&&data[i]<235&&data[i+1]>50&&data[i+1]<120&&data[i+2]<65)n++;}return n>=30;};
  let state='reset',frameNo=0,target=322,k=0,released=false,missing=0,done=false,last=null;
  const seen=[true,true,true,true,true],disappear=[0,0,0,0,0],returns=[0,0,0,0,0];
  const begin=performance.now();send('space',true);
  try{while(performance.now()-begin<25000){
    await new Promise(resolve=>requestAnimationFrame(resolve));frameNo++;
    const data=capture(),pl=player(data),ground=pl&&pl.w<=14&&pl.h>=27&&Math.abs(pl.y-223)<=3;
    const log=tag=>records.push({tag,at:performance.now()-begin,player:pl,disappear:[...disappear],returns:[...returns],png:copy.toDataURL('image/png')});
    if(pl)for(let i=0;i<5;i++){const v=visible(data,318+72*i);if(v!==seen[i]){v?returns[i]++:disappear[i]++;seen[i]=v;log('plank-'+i+(v?'-return':'-disappear'));}}
    if(frameNo===2)send('space',false);
    if(frameNo%12===0)log(state+'-frame-'+frameNo);
    if(state==='reset'&&ground&&pl.x<200){log('spawn');send('right',true);state='approach';}
    else if(state==='approach'&&pl&&pl.x>=258){send('right',false);state='wait';log('first-edge');}
    else if(state==='wait'&&ground&&seen[k]&&disappear[k]>0&&(k<4||returns[k]>=2)){send('right',true);send('jump',true);released=false;state='jump';log('jump-'+k);}
    else if(state==='jump'&&pl){
      if(pl.x>=target){send('right',false);send('jump',false);released=true;}
      if(released&&ground){k++;log('land-'+k);if(k===5){target=690;send('right',true);send('jump',true);released=false;state='final-jump';}else{target=322+72*k;state='wait';}}
    }
    else if(state==='final-jump'&&pl){if(pl.x>690){send('jump',false);state='door';}}
    else if(state==='door'&&!pl){send('right',false);log('door-animation');done=true;break;}
    if(pl){last=pl;missing=0;}else if(state!=='reset'&&state!=='door'&&++missing>18){log('failure');break;}
  }}finally{for(const name of [...held])send(name,false);}
  return{done,state,k,frameNo,last,disappear,returns,records};
})()`});
if(result.exceptionDetails)throw Error(JSON.stringify(result.exceptionDetails));
const value=result.result.value;
for(let i=0;i<value.records.length;i++){const r=value.records[i],out='/tmp/poki6-4-controller-'+String(i).padStart(3,'0')+'.png';await fs.writeFile(out,Buffer.from(r.png.split(',')[1],'base64'));delete r.png;r.file=out;}
await fs.writeFile('/tmp/poki6-4-controller-route.json',JSON.stringify(value,null,2));
console.log({...value,records:value.records.length});
