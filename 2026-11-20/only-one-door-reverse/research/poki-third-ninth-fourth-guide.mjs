const fs=await import('node:fs/promises');
const root='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research/';
await fs.writeFile('/tmp/poki-guide-times.json',JSON.stringify([705,706,707,708,709,710,711,712]));
const code=(await fs.readFile(root+'poki-third-second-door-guide.mjs','utf8'))
  .replace("root+'/poki-live/third-second-door/guide-fourth-'",
    "root+'/poki-live/third-ninth/guide-fourth-'");
await new Function('taskSpace','return (async()=>{'+code+'})()')(taskSpace);
