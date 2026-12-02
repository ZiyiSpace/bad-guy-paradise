const fs=await import('node:fs/promises');
const root='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research';
await fs.mkdir(root+'/poki-live/third-sixteenth',{recursive:true});
let code=await fs.readFile(root+'/poki-third-thirteenth-detail.mjs','utf8');
code=code.replaceAll('poki-thirteenth-detail-ranges','poki-sixteenth-detail-ranges')
  .replaceAll('third-thirteenth','third-sixteenth');
await new Function('taskSpace','return (async()=>{'+code+'})()')(taskSpace);
