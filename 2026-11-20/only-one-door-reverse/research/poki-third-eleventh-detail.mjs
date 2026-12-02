const fs=await import('node:fs/promises');
const root='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research/';
const session=JSON.parse(await fs.readFile('/tmp/poki-browser-session.json','utf8'));
const entry=(await listTaskSpaces()).find(s=>s.id===session.taskSpaceId);
if(!entry||entry.ownership!=='agent')throw Error('Existing browser space is not under agent control');
const task=await taskSpace(session.taskSpaceId);
console.log({space:task.spaceId,pages:await task.pages()});
const times=JSON.parse(await fs.readFile(root+'poki-eleventh-detail-times.json','utf8'));
let code=(await fs.readFile(root+'poki-third-second-door-guide.mjs','utf8'))
  .replace(/const times=JSON.parse\([\s\S]*?\);/,'const times='+JSON.stringify(times)+';')
  .replace("root+'/poki-live/third-second-door/guide-fourth-'",
    "root+'/poki-live/third-eleventh/guide-eleventh-'");
await new Function('taskSpace','return (async()=>{'+code+'})()')(taskSpace);
