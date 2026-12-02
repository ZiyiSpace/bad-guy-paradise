const fs=await import('node:fs/promises');
const root='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research/';
const session=JSON.parse(await fs.readFile('/tmp/poki-browser-session.json','utf8'));
const p=(await taskSpace(session.taskSpaceId)).page(session.guide);
await p.waitForFunction(()=>document.querySelector('video')?.readyState>=2,
  undefined,{timeout:15000});
await fs.mkdir(root+'poki-live/third-fourteenth',{recursive:true});
let code=(await fs.readFile(root+'poki-third-second-door-guide.mjs','utf8'))
  .replace(/const times=JSON.parse\([\s\S]*?\);/,
    'const times=Array.from({length:49},(_,i)=>1170+i*5);')
  .replace("root+'/poki-live/third-second-door/guide-fourth-'",
    "root+'/poki-live/third-fourteenth/guide-fourteenth-'");
await new Function('taskSpace','return (async()=>{'+code+'})()')(taskSpace);
