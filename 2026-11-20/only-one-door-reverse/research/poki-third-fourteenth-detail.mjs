const fs=await import('node:fs/promises');
const root='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research';
const session=JSON.parse(await fs.readFile('/tmp/poki-browser-session.json','utf8'));
let code=await fs.readFile(root+'/poki-third-thirteenth-detail.mjs','utf8');
code=code.replaceAll('poki-thirteenth-detail-ranges','poki-fourteenth-detail-ranges')
  .replaceAll('third-thirteenth','third-fourteenth');
await new Function('taskSpace','return (async()=>{'+code+'})()')(taskSpace);
