const fs=await import('node:fs/promises');
const root='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research';
const options=JSON.parse(await fs.readFile('/tmp/poki13-request.json','utf8'));
Object.assign(options,{tag:'poki2-final-fresh-continuous-r99',
  action:root+'/poki-second-finale-route-full.js',
  resetDomKey:false,duration:40000,every:20,
  rowMasks:[108,144,180,216,252,288,324,360,380,384,390,392,396,432,468,504]});
await fs.writeFile('/tmp/poki13-request.json',JSON.stringify(options,null,2));
const script=await fs.readFile(root+'/poki-thirteenth-capture.mjs','utf8');
await new (Object.getPrototypeOf(async function(){}).constructor)('taskSpace',script)(taskSpace);
