const fs=await import('node:fs/promises');
const root='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research';
let action=await fs.readFile(root+'/poki-second-finale-native-full-action.js','utf8');
action=action.replace("capture('second-arena-entry');mark('gap-saw-run');",
  "capture('second-arena-entry');mark('gap-after-switch-back');");
action=action.replace("}else if(state==='gap-saw-run'){",` }else if(state==='gap-after-switch-back'){
    const under=rowMasks.find(r=>r.y===408)?.ranges.find(r=>
      r[0]<=pl.x+6&&r[1]>pl.x+6);
    if(under){
      const target=under[0]+150;
      steer(target);
      if(Math.abs(pl.x-target)<=9){
        release();capture('after-gap-switch-stand');mark('gap-after-switch-low');
      }
    }
  }else if(state==='gap-after-switch-low'){
    release();
    const low=rowMasks.find(r=>r.y===324)?.ranges.some(r=>
      r[0]<pl.x&&r[1]>pl.x-150&&r[1]-r[0]>=30);
    if(low){capture('after-gap-saw-low');mark('gap-after-switch-clear');}
  }else if(state==='gap-after-switch-clear'){
    release();
    const low=rowMasks.find(r=>r.y===324)?.ranges.some(r=>
      r[0]<pl.x&&r[1]>pl.x-150&&r[1]-r[0]>=30);
    const high=rowMasks.find(r=>r.y===288)?.ranges.some(r=>
      r[0]<pl.x&&r[1]>pl.x-150&&r[1]-r[0]>=30&&r[1]-r[0]<=78);
    if(!low&&high&&stateAge()>150)mark('gap-after-switch-press');
  }else if(state==='gap-after-switch-press'){
    const under=rowMasks.find(r=>r.y===408)?.ranges.find(r=>
      r[0]<=pl.x+6&&r[1]>pl.x+6);
    if(under){
      const target=under[0]+90;
      steer(target);
      if(Math.abs(pl.x-target)<=9){
        release();capture('after-gap-switch-stepped');mark('gap-after-switch-effect');
      }
    }
  }else if(state==='gap-after-switch-effect'){
    release();capture('after-gap-switch-effect');mark('gap-saw-run');
  }else if(state==='gap-saw-run'){`);
action=action.replace("}else if(state==='gap-saw-run'){\n    send('right',true);",` }else if(state==='gap-corridor-low'){
    release();
    const low=rowMasks.find(r=>r.y===324)?.ranges.some(r=>
      r[0]>pl.x+30&&r[0]<pl.x+180&&r[1]-r[0]>=30&&r[1]-r[0]<=78);
    if(low){capture('corridor-saw-low');mark('gap-corridor-rise');}
  }else if(state==='gap-corridor-rise'){
    release();
    const low=[288,324].some(y=>rowMasks.find(r=>r.y===y)?.ranges.some(r=>
      r[0]>pl.x+30&&r[0]<pl.x+180&&r[1]-r[0]>=30&&r[1]-r[0]<=78));
    const high=rowMasks.find(r=>r.y===216)?.ranges.some(r=>
      r[0]>pl.x+30&&r[0]<pl.x+180&&r[1]-r[0]>=30&&r[1]-r[0]<=78);
    if(!low&&high){capture('corridor-saw-clear');mark('gap-saw-run');}
  }else if(state==='gap-saw-run'){
    const warning=rowMasks.find(r=>r.y===288)?.ranges.some(r=>
      (r[0]+r[1])/2>pl.x+50&&(r[0]+r[1])/2<pl.x+120&&
      r[1]-r[0]>=30&&r[1]-r[0]<=78);
    if(warning){release();capture('corridor-saw-stand');mark('gap-corridor-low');}
    else send('right',true);`);
action+=`
if(state.startsWith('gap-')&&stateAge()>100&&
  rowMasks.find(r=>r.y===108)?.ranges.some(r=>r[0]===0&&r[1]>=135&&r[1]<=141)&&
  rowMasks.find(r=>r.y===108)?.ranges.some(r=>r[0]>=567&&r[0]<=573&&r[1]-r[0]>=33&&r[1]-r[0]<=39)){
  release();capture('source-retry-entrance');stop=true;
}
`;
await fs.writeFile(root+'/poki-second-finale-after-gap-switch-action.js',action);
const options=JSON.parse(await fs.readFile('/tmp/poki13-request.json','utf8'));
action=action.replace("if(state==='start'){release();capture('entry');mark('left-approach');}",
  "if(state==='start'){release();capture('entry');mark('gap-after-switch-back');}");
await fs.writeFile(root+'/poki-second-finale-after-gap-switch-action.js',action);
Object.assign(options,{tag:'poki2-final-last-switch-r113',
  action:root+'/poki-second-finale-after-gap-switch-action.js',
  resetDomKey:false,duration:30000,every:20});
await fs.writeFile('/tmp/poki13-request.json',JSON.stringify(options,null,2));
const script=await fs.readFile(root+'/poki-thirteenth-capture.mjs','utf8');
await new (Object.getPrototypeOf(async function(){}).constructor)('taskSpace',script)(taskSpace);
