const fs=await import('node:fs/promises');
const root='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research';
const session=JSON.parse(await fs.readFile('/tmp/poki-browser-session.json','utf8'));
if(!session.guide)throw Error('Guide page is not recorded in browser session');
const p=(await taskSpace(session.taskSpaceId)).page(session.guide);
await p.cdp('Page.bringToFront');
console.log(await p.evaluate(()=>{
  const v=document.querySelector('video');v.pause();v.muted=true;
  return {ready:v.readyState,time:v.currentTime,width:v.videoWidth,height:v.videoHeight};
}));
const times=JSON.parse(await fs.readFile('/tmp/poki-guide-times.json','utf8').catch(
  ()=>'[140,141,142,143,144,145,146,148]'));
for(const time of times){
  const result=await p.evaluate(async time=>{
    const v=document.querySelector('video');v.pause();
    const done=new Promise(resolve=>{
      const timer=setTimeout(()=>resolve(false),6000);
      v.addEventListener('seeked',()=>{clearTimeout(timer);resolve(true);},{once:true});
    });
    v.currentTime=time;
    if(!await done)throw Error('Video seek did not finish');
    await new Promise(requestAnimationFrame);
    const c=document.createElement('canvas');c.width=v.videoWidth;c.height=v.videoHeight;
    c.getContext('2d').drawImage(v,0,0);
    return {time:v.currentTime,png:c.toDataURL('image/png')};
  },time);
  const path=root+'/poki-live/third-second-door/guide-fourth-'+time+'.png';
  await fs.writeFile(path,Buffer.from(result.png.split(',')[1],'base64'));
  console.log({time:result.time,path});
}
