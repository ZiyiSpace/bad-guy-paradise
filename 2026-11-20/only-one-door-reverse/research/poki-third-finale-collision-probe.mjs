const fs=await import('node:fs/promises');
const root='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research/';
const cfg=JSON.parse(await fs.readFile(root+'poki-third-finale-opening-route.json','utf8'));
cfg.reset=false;cfg.tag='poki3-finale-collision-opening-'+Date.now();cfg.screenshot=false;
for(const phase of cfg.phases)phase.sampleMs=1;
await fs.writeFile('/tmp/poki-seventh-probe.json',JSON.stringify(cfg));
const run=async code=>new Function('taskSpace','return (async()=>{'+code+'})()')(taskSpace);
const opening=await run(await fs.readFile(root+'poki-seventh-third-probe.mjs','utf8'));
if(opening.phases.at(-1).reason!=='target')throw Error('Safe ledge not reached');
let ring=await fs.readFile(root+'poki-third-finale-ring-controller.mjs','utf8');
ring=ring.replace("if(!outcome)await evaluate(`(async()=>{for(let i=0;i<13;i++)await new Promise(requestAnimationFrame)})()`);",
  "if(!outcome)await evaluate(`(async()=>{for(let i=0;i<13;i++){await new Promise(requestAnimationFrame);__ring.read('fall-'+i)}})()`);");
ring=ring.replace("row.actor.x>=917&&row.actor.y>=401","row.actor.x>=867&&row.actor.y>=401");
ring=ring.replace("const final=await read('final');",
  "await evaluate(`(async()=>{for(let i=0;i<18;i++){await new Promise(requestAnimationFrame);__ring.read('idle-teeth-'+i)}})()`);const final=await read('final');");
console.log(await run(ring));
