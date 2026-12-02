const fs=await import('node:fs/promises');
const root='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research/';
await fs.writeFile('/tmp/poki-guide-times.json',JSON.stringify([718,720,722,724,726,728,730,732]));
const code=(await fs.readFile(root+'poki-third-second-door-guide.mjs','utf8'))
  .replace("root+'/poki-live/third-second-door/guide-fourth-'",
    "root+'/poki-live/third-ninth/guide-fifth-'");
await new Function('taskSpace','return (async()=>{'+code+'})()')(taskSpace);
