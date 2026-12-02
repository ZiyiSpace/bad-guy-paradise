const fs=await import('node:fs/promises');
const root='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research/';
await fs.writeFile('/tmp/poki-guide-times.json',JSON.stringify(
  [763,764,765,766,767,768,769,770,771,772,773,774,775,776,777,
    786,787,788,789,791,792,794,795,796,797,798,799,800,801,802]));
const code=(await fs.readFile(root+'poki-third-second-door-guide.mjs','utf8'))
  .replace("root+'/poki-live/third-second-door/guide-fourth-'",
    "root+'/poki-live/third-ninth/guide-tenth-'");
await new Function('taskSpace','return (async()=>{'+code+'})()')(taskSpace);
