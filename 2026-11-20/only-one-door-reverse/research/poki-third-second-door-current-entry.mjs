const fs=await import('node:fs/promises');
const root='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research';
await fs.writeFile('/tmp/poki-third-entry.json',JSON.stringify({
  directory:'third-second-door',tag:'source-entry-3-2-1-current',
  solidRgb:[158,120,66],frames:12,
  rows:Array.from({length:30},(_,i)=>i*18)
}));
const script=await fs.readFile(root+'/poki-third-visible-entry.mjs','utf8');
await new (Object.getPrototypeOf(async function(){}).constructor)('taskSpace',script)(taskSpace);
