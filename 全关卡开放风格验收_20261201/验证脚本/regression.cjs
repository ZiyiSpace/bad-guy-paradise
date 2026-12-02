const fs=require('node:fs'),crypto=require('node:crypto');
const base='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-replica';
const tmp=__dirname;
const old=JSON.parse(fs.readFileSync(tmp+'/levels-before.json')),levels=require(base+'/outputs/js/levels.js');
const core=require(base+'/outputs/js/core.js'),cond=require(base+'/tests/route-condition.js');
const input=require(base+'/tests/route-input.js'),avoid=require(base+'/tests/tenth-fourth-input.js');
const rows=[],failures=[],hashes=JSON.parse(fs.readFileSync(tmp+'/baseline-hashes.json'));
const modified=Object.keys(hashes).filter(p=>crypto.createHash('sha256').update(fs.readFileSync(base+'/outputs/'+p)).digest('hex')!==hashes[p]);
const allowed=['index.html','js/levels.js','js/clockwork-art.js','js/render.js'];
if(modified.some(p=>!allowed.includes(p)))throw Error('Unexpected code change '+modified);
function cleanLevel(l){const c={...l};delete c.platforms;delete c.openScenery;return c;}
function cleanRuntime(rt,remove,edges){
  const c={...rt};delete c.level;delete c.particles;
  c.platforms=rt.platforms.filter(p=>!remove.includes(p.id)&&!edges.includes(p.id));
  return JSON.stringify(c);
}
function routePair(before,after,skipJump=-1){
  const a=core.createRuntime(before),b=core.createRuntime(after);let phase=0,started=0,ob={};
  const removed=after.openScenery.removed,edges=after.openScenery.edgeFloors;
  let firstMismatch=null;
  while(a.time<(before.routeTimeout||18)&&a.status==='playing'&&b.status==='playing'){
    while(phase<before.route.length&&cond(a,before.route[phase],a.time-started+1e-9)){phase++;started=a.time;}
    const p=before.route[phase];
    const keys=p?(p.avoidObstacles?avoid(a,p,ob):input(a,p,a.time-started)):{};
    if(phase===skipJump)keys.jump=false;
    a.step(1/120,keys);b.step(1/120,keys);
    if(cleanRuntime(a,removed,edges)!==cleanRuntime(b,removed,edges)){
      firstMismatch={time:a.time,phase,oldPlayer:a.player,newPlayer:b.player,oldStatus:a.status,newStatus:b.status};break;
    }
  }
  return {equal:!firstMismatch&&a.status===b.status,oldStatus:a.status,newStatus:b.status,time:a.time,firstMismatch};
}
for(let i=0;i<levels.length;i++){
  const before=old[i],level=levels[i];if(before.id!==level.id)throw Error('Level order');
  if(JSON.stringify(cleanLevel(before))!==JSON.stringify(cleanLevel(level)))throw Error('Mechanism data change '+level.id);
  const removed=level.openScenery.removed,edge=level.openScenery.edgeFloors;
  const retained=level.platforms.filter(p=>!edge.includes(p.id));
  if(JSON.stringify(before.platforms.filter(p=>!removed.includes(p.id)))!==JSON.stringify(retained))
    throw Error('Protected platform change '+level.id);
  const route=routePair(before,level),missed=[];
  // Omit a jump at each actual jump phase; compare the failure rather than only
  // successful play. Skip flight/autonomous input where jump is synthesized.
  if(removed.length)for(let phase=0;phase<before.route.length;phase++){
    if(!before.route[phase].jump)continue;
    missed.push({phase,...routePair(before,level,phase)});
  }
  const row={id:level.id,removed,edges:edge,beams:Object.keys(level.openScenery.beams),route,missed};
  rows.push(row);
  if(!route.equal||route.newStatus!=='won'||missed.some(r=>!r.equal))failures.push(row);
}
fs.writeFileSync(tmp+'/regression.json',JSON.stringify({modified,levels:rows.length,rows,failures},null,2));
console.log({levels:rows.length,won:rows.filter(r=>r.route.newStatus==='won').length,
  exact:rows.filter(r=>r.route.equal).length,geometryLevels:rows.filter(r=>r.removed.length).length,
  removed:rows.reduce((n,r)=>n+r.removed.length,0),edges:rows.reduce((n,r)=>n+r.edges.length,0),
  beams:rows.reduce((n,r)=>n+r.beams.length,0),missed:rows.reduce((n,r)=>n+r.missed.length,0),
  failures:failures.map(r=>({id:r.id,route:r.route.firstMismatch,missed:r.missed.filter(m=>!m.equal)})),modified});
if(failures.length)process.exitCode=1;
