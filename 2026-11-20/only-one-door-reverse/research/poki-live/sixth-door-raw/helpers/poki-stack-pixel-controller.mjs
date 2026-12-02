const task=await taskSpace(6),p=task.page('p1'),fs=await import('node:fs/promises');
const tree=(await p.cdp('Page.getFrameTree')).frameTree;
const frames=[];const collect=t=>{frames.push(t.frame);for(const c of t.childFrames||[])collect(c);};collect(tree);
const frame=frames.find(f=>f.url.includes('.gdn.poki.com/')&&f.url.includes('/index.html'));
const ctx=await p.cdp('Page.createIsolatedWorld',{frameId:frame.id,worldName:'visible-pixel-keyboard-controller'});
const result=await p.cdp('Runtime.evaluate',{contextId:ctx.executionContextId,awaitPromise:true,returnByValue:true,expression:`(async()=>{
  const source=document.querySelector('canvas');
  const copy=document.createElement('canvas');copy.width=960;copy.height=540;
  const context=copy.getContext('2d',{willReadFrequently:true});
  const records=[],held=new Set(),keys={left:['ArrowLeft','ArrowLeft',37],right:['ArrowRight','ArrowRight',39],jump:['ArrowUp','ArrowUp',38],space:['Space',' ',32]};
  const send=(name,down)=>{if(held.has(name)===down)return;down?held.add(name):held.delete(name);const [code,key,keyCode]=keys[name];source.dispatchEvent(new KeyboardEvent(down?'keydown':'keyup',{code,key,keyCode,which:keyCode,bubbles:true}));};
  const setMove=dir=>{send('left',dir==='left');send('right',dir==='right');};
  const capture=()=>{context.drawImage(source,0,0,960,540);return context.getImageData(0,0,960,540).data;};
  const player=data=>{
    let minx=960,maxx=-1,miny=540,maxy=-1;
    for(let y=175;y<465;y++)for(let x=175;x<786;x++){const i=(y*960+x)*4;if(data[i]<45&&data[i+1]<45&&data[i+2]<45){minx=Math.min(minx,x);maxx=Math.max(maxx,x);miny=Math.min(miny,y);maxy=Math.max(maxy,y);}}
    if(maxx-minx>22||maxx<0||maxy-miny<17)return null;
    return {x:minx,y:miny,w:maxx-minx+1,h:maxy-miny+1};
  };
  const spans=(data,y)=>{
    const out=[];let start=null;
    for(let x=354;x<=606;x++){
      const i=(y*960+x)*4;
      const solid=x<606&&data[i]>150&&data[i]<235&&data[i+1]>50&&data[i+1]<120&&data[i+2]<65;
      if(solid&&start===null)start=x;
      if(!solid&&start!==null){out.push([start,x]);start=null;}
    }
    return out;
  };
  let state='reset',top=432,k=0,released=false,last=null,frames=0,missing=0,done=false;
  const begin=performance.now();
  send('space',true);
  try{
    while(performance.now()-begin<30000){
      await new Promise(resolve=>requestAnimationFrame(resolve));frames++;
      const data=capture(),pl=player(data);
      const ground=(y)=>pl&&pl.w<=14&&pl.h>=27&&Math.abs(pl.y-(y-29))<=3;
      const log=tag=>records.push({tag,at:performance.now()-begin,player:pl,png:copy.toDataURL('image/png')});
      if(frames===2)send('space',false);
      if(frames%12===0)log(state+'-frame-'+frames);
      if(state==='reset'&&ground(252)&&pl.x<260){log('spawn');setMove('right');state='approach';}
      else if(state==='approach'&&pl&&pl.x>=328){send('jump',true);state='entry';log('entry-jump');}
      else if(state==='entry'&&pl&&pl.x>=466){setMove(null);send('jump',false);state='ground';log('entry-stop');}
      else if(state==='ground'&&ground(top)){state='arrival';log('ground-'+top);}
      else if(state==='arrival'&&ground(top)){
        const pieces=spans(data,top-34);
        const incoming=pieces.find(([a,b])=>a<604&&b>356);
        const distance=incoming?(incoming[0]===354?pl.x-incoming[1]:incoming[0]-(pl.x+8)):Infinity;
        if(incoming&&distance<=95){setMove(k===4?'right':null);send('jump',true);released=false;state='slab-jump';log('takeoff-'+k);}
        else setMove(pl.x<(k===4?504:472)?'right':pl.x>(k===4?516:486)?'left':null);
      }
      else if(state==='slab-jump'&&pl){
        if(k===4&&pl.x>=528)setMove(null);
        if(!released&&pl.y<top-62){send('jump',false);released=true;}
        if(released&&ground(top-36)){
          top-=36;k++;log('slab-land-'+k);
          if(k===5){setMove('right');send('jump',true);state='exit-jump';log('exit-takeoff');}
          else{state='arrival';}
        }
      }
      else if(state==='exit-approach'&&pl&&pl.x>=529){send('jump',true);state='exit-jump';log('exit-takeoff');}
      else if(state==='exit-jump'&&pl){if(pl.x>608)send('jump',false);if(pl.x>690)state='door';}
      else if(state==='door'&&!pl){setMove(null);send('jump',false);log('door-animation');done=true;break;}
      if(pl){last=pl;missing=0;}else if(state!=='reset'&&state!=='door'){missing++;if(missing>15){log('failure');break;}}
    }
  }finally{for(const name of [...held])send(name,false);}
  return {done,state,top,k,frames,last,records};
})()`});
if(result.exceptionDetails)throw Error(JSON.stringify(result.exceptionDetails));
const value=result.result.value;
for(let i=0;i<value.records.length;i++){
  const r=value.records[i],out='/tmp/poki6-3-controller-'+String(i).padStart(3,'0')+'.png';
  await fs.writeFile(out,Buffer.from(r.png.split(',')[1],'base64'));delete r.png;r.file=out;
}
await fs.writeFile('/tmp/poki6-3-controller-route.json',JSON.stringify(value,null,2));
console.log({...value,records:value.records.length});
