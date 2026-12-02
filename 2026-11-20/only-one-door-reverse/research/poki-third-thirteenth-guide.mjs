const fs=await import('node:fs/promises');
const root='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research/';
await fs.mkdir(root+'poki-live/third-thirteenth',{recursive:true});
let code=(await fs.readFile(root+'poki-third-second-door-guide.mjs','utf8'))
  .replace(/const times=JSON.parse\([\s\S]*?\);/,
    'const times=[1054,1055,1060,1065,1070,1075,1080,1085,1090,1095,1100,1105,1110,1115,1120,1125,1130,1135,1140,1145,1150,1155,1160,1165,1170,1175,1180,1185,1190,1195];')
  .replace("root+'/poki-live/third-second-door/guide-fourth-'",
    "root+'/poki-live/third-thirteenth/guide-thirteenth-'");
await new Function('taskSpace','return (async()=>{'+code+'})()')(taskSpace);
