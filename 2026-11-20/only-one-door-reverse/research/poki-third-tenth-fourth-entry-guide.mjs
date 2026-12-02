const fs=await import('node:fs/promises');
const root='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research/';
await fs.writeFile('/tmp/poki-guide-times.json',JSON.stringify(
  [779.8,779.9,780.1,780.2,780.3,780.4,780.6,780.7,780.8,780.9,
    781.1,781.2,781.3,781.4]));
const code=(await fs.readFile(root+'poki-third-second-door-guide.mjs','utf8'))
  .replace("root+'/poki-live/third-second-door/guide-fourth-'",
    "root+'/poki-live/third-ninth/guide-tenth-'");
await new Function('taskSpace','return (async()=>{'+code+'})()')(taskSpace);
