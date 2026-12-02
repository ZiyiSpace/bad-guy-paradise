const fs=await import('node:fs/promises');
const root='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research/';
const batch=Date.now();
const run=async name=>(new Function('taskSpace','return (async()=>{'+await fs.readFile(root+name,'utf8')+'})()'))(taskSpace);
const probe=async name=>{
  const cfg=JSON.parse(await fs.readFile(root+name,'utf8'));
  cfg.tag+='-'+batch;
  cfg.screenshot=false;
  await fs.writeFile('/tmp/poki-seventh-probe.json',JSON.stringify(cfg));
  return run('poki-seventh-third-probe.mjs');
};
const opening=await probe('poki-third-finale-opening-route.json');
if(opening.phases.at(-1).reason!=='target'||opening.phases.at(-1).worldX<680)
  throw Error('Opening did not reach safe ledge');
const ring=await run('poki-third-finale-ring-controller.mjs');
if(ring.outcome!=='floor')throw Error('Ring crossing failed');
await probe('poki-third-finale-stair-staging.json');
const stairs=await run('poki-third-finale-stairs-controller.mjs');
if(stairs.outcome!=='top')throw Error('Stairs did not reach the lift floor');
const lift=await probe('poki-third-finale-safe-lift-route.json');
if(lift.phases.at(-1).reason!=='target'||lift.phases.at(-1).worldX<1830)
  throw Error('Lift did not reach upper corridor');
return {batch,outcome:'upper-corridor',final:lift.phases.at(-1)};
