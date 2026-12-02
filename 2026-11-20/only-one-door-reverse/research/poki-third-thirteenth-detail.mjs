const fs=await import('node:fs/promises');
const root='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research';
const session=JSON.parse(await fs.readFile('/tmp/poki-browser-session.json','utf8'));
const task=await taskSpace(session.taskSpaceId);
const p=task.page(session.guide);
await p.cdp('Page.bringToFront');
const ranges=JSON.parse(await fs.readFile('/tmp/poki-thirteenth-detail-ranges.json','utf8').catch(()=>'[[1098,1119,0.5]]'));
const observations=[];
for(const [start,end,step] of ranges) {
  for(let time=start;time<=end+.0001;time+=step) {
    time=Math.round(time*1000)/1000;
    const result=await p.evaluate(async time=>{
      const v=document.querySelector('video');v.pause();v.muted=true;
      if(Math.abs(v.currentTime-time)>.001) {
        const done=new Promise(resolve=>{
          const timer=setTimeout(()=>resolve(false),6000);
          v.addEventListener('seeked',()=>{clearTimeout(timer);resolve(true);},{once:true});
        });
        v.currentTime=time;
        if(!await done)throw Error('Video seek did not finish');
      }
      await new Promise(requestAnimationFrame);
      const c=document.createElement('canvas');c.width=v.videoWidth;c.height=v.videoHeight;
      const ctx=c.getContext('2d');ctx.drawImage(v,0,0);
      return {time:v.currentTime,png:c.toDataURL('image/png')};
    },time);
    const path=root+'/poki-live/third-thirteenth/detail-'+time+'.png';
    await fs.writeFile(path,Buffer.from(result.png.split(',')[1],'base64'));
    observations.push({time:result.time,path});
  }
}
await fs.writeFile(root+'/poki-live/third-thirteenth/detail-log.json',JSON.stringify(observations,null,2));
console.log({frames:observations.length,first:observations[0],last:observations.at(-1)});
