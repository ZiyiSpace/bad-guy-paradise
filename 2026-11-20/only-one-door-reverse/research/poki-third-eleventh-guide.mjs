const fs=await import('node:fs/promises');
const root='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research/';
await fs.mkdir(root+'poki-live/third-eleventh',{recursive:true});
let code=(await fs.readFile(root+'poki-third-second-door-guide.mjs','utf8'))
  .replace(/const times=JSON.parse\([\s\S]*?\);/,
    'const times=[810,815,820,825,830,835,840,845,850,855,860,865,870,875,880];')
  .replace("root+'/poki-live/third-second-door/guide-fourth-'",
    "root+'/poki-live/third-eleventh/guide-eleventh-'");
await new Function('taskSpace','return (async()=>{'+code+'})()')(taskSpace);
