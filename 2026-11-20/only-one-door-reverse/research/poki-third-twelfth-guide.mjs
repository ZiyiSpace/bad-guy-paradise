const fs=await import('node:fs/promises');
const root='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research/';
await fs.mkdir(root+'poki-live/third-twelfth',{recursive:true});
let code=(await fs.readFile(root+'poki-third-second-door-guide.mjs','utf8'))
  .replace(/const times=JSON.parse\([\s\S]*?\);/,
    'const times=[938,940,945,950,955,960,965,970,975,980,985,990,995,1000,1005,1010,1015,1020,1025,1030,1035,1040,1045,1050,1055,1060,1065,1070,1075,1080];')
  .replace("root+'/poki-live/third-second-door/guide-fourth-'",
    "root+'/poki-live/third-twelfth/guide-twelfth-'");
await new Function('taskSpace','return (async()=>{'+code+'})()')(taskSpace);
