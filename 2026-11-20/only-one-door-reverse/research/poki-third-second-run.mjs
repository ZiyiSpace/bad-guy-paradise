const fs=await import('node:fs/promises');
const root='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research';
const options=JSON.parse(await fs.readFile('/tmp/poki13-request.json','utf8'));
Object.assign(options,{tag:'poki3-second-continuous-r19',
  action:root+'/poki-third-second-action.js',resetDomKey:true,
  topDirection:'left',thirdLadder:true,bottomFoot:324,duration:45000,every:15,
  rowMasks:[18,36,72,96,108,120,144,162,180,198,216,234,252,264,288,306,312,324,360,384,396,408,432],
  outputDirectory:root+'/poki-live/third-second/'});
await fs.writeFile('/tmp/poki13-request.json',JSON.stringify(options,null,2));
const script=await fs.readFile(root+'/poki-thirteenth-capture.mjs','utf8');
await new (Object.getPrototypeOf(async function(){}).constructor)('taskSpace',script)(taskSpace);
