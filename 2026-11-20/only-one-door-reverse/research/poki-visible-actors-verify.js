'use strict';
const fs=require('node:fs');
const assert=require('node:assert/strict');
const {Tracker}=require('./poki-visible-actors');
const samples=JSON.parse(fs.readFileSync('/tmp/poki-visible-actor-samples.json','utf8'));
const expected=[4,4,4,3,4,2,1,2,1,1];
const results=samples.map((s,i)=>{
  const result=new Tracker().read(Uint8Array.from(s.rgba),s.width,s.height,0);
  assert.equal(result.actors.length,expected[i],s.file);
  return {file:s.file,...result};
});
// Compare the old whole-frame box with separate components on actual four-actor pixels.
const first=samples[0],d=Uint8Array.from(first.rgba);
let left=960,right=-1,top=540,bottom=-1;
for(let y=30;y<530;y++)for(let x=0;x<960;x++){
  const i=(y*960+x)*4;
  if(d[i]<25&&d[i+1]<25&&d[i+2]<25){
    left=Math.min(left,x);right=Math.max(right,x);top=Math.min(top,y);bottom=Math.max(bottom,y);
  }
}
assert.ok(right-left>200&&bottom-top>200,'old aggregate detector rejects this real frame');
// A changed animation frame must preserve all four IDs, including the top lane.
const tracker=new Tracker();
const initial=tracker.read(d,960,540,0);
const again=tracker.read(d,960,540,34);
assert.deepEqual(again.actors.map(a=>a.id),initial.actors.map(a=>a.id));
// Exercise temporary visibility loss without inventing an actor in an empty lane.
const masked=Uint8Array.from(d);
const actor=initial.actors[1];
for(let y=actor.y;y<actor.y+actor.h;y++)for(let x=actor.x;x<actor.x+actor.w;x++){
  const i=(y*960+x)*4;masked[i]=120;masked[i+1]=140;masked[i+2]=120;
}
const partial=tracker.read(masked,960,540,68);
assert.equal(partial.actors.length,3);
assert.ok(!partial.actors.some(a=>a.id===actor.id));
const restored=tracker.read(d,960,540,102);
assert.deepEqual(restored.actors.map(a=>a.id),initial.actors.map(a=>a.id));
const report={method:'Recorded guide and native canvas pixels only; component detection and ID persistence.',
  results,comparison:{oldWholeFrameBox:{x:left,y:top,w:right-left+1,h:bottom-top+1},
    oldRejected:true,newActorCount:initial.actors.length},
  secondRound:{stableIds:true,temporaryOcclusion:true,noInventedFifthActor:true},
  pending:'Live native tenth-room validation; track swaps when sprites fully overlap.'};
fs.writeFileSync(__dirname+'/poki-visible-actors-verification.json',JSON.stringify(report,null,2));
console.log({counts:results.map(r=>({file:r.file,count:r.actors.length})),comparison:report.comparison,
  secondRound:report.secondRound});
