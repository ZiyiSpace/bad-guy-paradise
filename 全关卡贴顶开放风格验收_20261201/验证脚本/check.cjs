const fs=require('node:fs'),crypto=require('node:crypto');
const base='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-replica';
const old=require('./levels-before.json'),levels=require(base+'/outputs/js/levels.js');
const core=require(base+'/outputs/js/core.js'),cond=require(base+'/tests/route-condition.js'),
 input=require(base+'/tests/route-input.js'),avoid=require(base+'/tests/tenth-fourth-input.js');
const failures=[],rows=[],hashes=require('./hashes-before.json');
const changed=Object.keys(hashes).filter(p=>crypto.createHash('sha256').update(fs.readFileSync(base+'/outputs/'+p)).digest('hex')!==hashes[p]);
const allowed=['js/open-scenery.js','js/render.js','js/clockwork-art.js'];
if(changed.some(p=>!allowed.includes(p)))throw Error('Unexpected file change '+changed);
function run(l,skip=-1) {
 const rt=core.createRuntime(l);let phase=0,started=0,ob={};
 const trace=crypto.createHash('sha256');
 while(rt.time<(l.routeTimeout||18)&&rt.status==='playing'){
  while(phase<l.route.length&&cond(rt,l.route[phase],rt.time-started+1e-9)){phase++;started=rt.time;}
  const p=l.route[phase],keys=p?(p.avoidObstacles?avoid(rt,p,ob):input(rt,p,rt.time-started)):{};
  if(phase===skip)keys.jump=false;
  rt.step(1/120,keys);
  const sample={...rt};delete sample.level;delete sample.particles;
  trace.update(JSON.stringify(sample));trace.update('\n');
 }
 return {status:rt.status,time:rt.time,phase,player:rt.player,cause:rt.deathCause,trace:trace.digest('hex')};
}
const strip=r=>{const {trace,...rest}=r;return rest;};
for(let i=0;i<levels.length;i++){
 const a=old[i],b=levels[i],top=b.openScenery.topStart;
 if(a.id!==b.id)throw Error('Level order changed');
 const ac=structuredClone(a),bc=structuredClone(b);
 delete ac.openScenery;delete bc.openScenery;
 if(top) {
  bc.spawn.y-=top.dy;
  for(const p of bc.platforms)if(top.platforms.includes(p.id))p.y-=top.dy;
  for(const s of bc.spikes||[])if(top.spikes.includes(s.id))s.y-=top.dy;
  for(const p of bc.pits||[])if(top.pits.includes(p.id)){
   p.y-=top.dy;if(p.bottom!==undefined)p.bottom-=top.dy;
  }
  if(b.id==='3-3-2')bc.events[1].when.yLt-=top.dy;
 }
 const dataPreserved=JSON.stringify(ac)===JSON.stringify(bc);
 const before=run(a),after=run(b),exact=before.trace===after.trace;
 const missed=[];
 if(top) for(let phase=0;phase<b.route.length;phase++){
  if(!b.route[phase].jump && !b.route[phase].jumpFor)continue;
  // jumpFor phases generate jump through route-input, so remove both forms.
  const aa=structuredClone(a),bb=structuredClone(b);
  aa.route[phase].jump=false;aa.route[phase].jumpFor=0;
  bb.route[phase].jump=false;bb.route[phase].jumpFor=0;
  missed.push({phase,before:strip(run(aa)),after:strip(run(bb))});
 }
 const row={id:b.id,dataPreserved,topStart:top,ceilings:Object.keys(b.openScenery.ceilings),
  before:strip(before),after:strip(after),exact,missed};
 if(!dataPreserved||after.status!=='won'||!top&&!exact)failures.push(row);
 rows.push(row);
}
// Compare stationary/head/side contact after translating the whole local room.
const contacts=[];
for(const id of ['2-11-1','3-3-2']){
 const a=old.find(l=>l.id===id),b=levels.find(l=>l.id===id),dy=b.openScenery.topStart.dy;
 for(const keys of [{},{jump:true},{left:true,jump:true},{right:true,jump:true}]){
  const x=core.createRuntime(a),y=core.createRuntime(b);let mismatch=null;
  for(let n=0;n<18;n++){
   x.step(1/120,keys);y.step(1/120,keys);
   const xp={...x.player},yp={...y.player};yp.y-=dy;
   // Translation changes floating-point rounding by ~3e-14; compare numeric
   // values at 1e-9 while requiring identical discrete contact states.
   if(Object.keys(xp).some(k=>typeof xp[k]==='number'?
     Math.abs(xp[k]-yp[k])>1e-9:JSON.stringify(xp[k])!==JSON.stringify(yp[k]))){
     mismatch={n,x:xp,y:yp};break;
   }
  }
  contacts.push({id,keys,equal:!mismatch,mismatch});
 }
}
const rightKill=[];
for(const l of [old.find(l=>l.id==='3-3-2'),levels.find(l=>l.id==='3-3-2')]){
 const rt=core.createRuntime(l);
 for(let i=0;i<3&&rt.status==='playing';i++)rt.step(1/120,{right:true});
 rightKill.push({status:rt.status,cause:rt.deathCause});
}
if(contacts.some(c=>!c.equal))failures.push({contacts});
if(rightKill.some(r=>r.status!=='dead'||r.cause!=='right-input'))failures.push({rightKill});
const summary={changed,levels:rows.length,won:rows.filter(r=>r.after.status==='won').length,
 unchangedRuntime:rows.filter(r=>r.exact).length,lifted:rows.filter(r=>r.topStart).map(r=>r.id),
 missed:rows.reduce((n,r)=>n+r.missed.length,0),contacts,rightKill,rows,failures};
fs.writeFileSync(__dirname+'/check.json',JSON.stringify(summary,null,2));
console.log({...summary,rows:undefined,rightKill:undefined});
if(failures.length)process.exitCode=1;
