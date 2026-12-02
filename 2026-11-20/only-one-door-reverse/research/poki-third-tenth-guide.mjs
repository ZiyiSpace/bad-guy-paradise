const fs=await import('node:fs/promises');
const root='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research/';
await fs.writeFile('/tmp/poki-guide-times.json',JSON.stringify([735,740,745,750,760,770,780,790]));
const code=(await fs.readFile(root+'poki-third-second-door-guide.mjs','utf8'))
  .replace("root+'/poki-live/third-second-door/guide-fourth-'",
    "root+'/poki-live/third-ninth/guide-tenth-'");
await new Function('taskSpace','return (async()=>{'+code+'})()')(taskSpace);
