const fs=await import('node:fs/promises');
const root='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research';
let action=await fs.readFile(root+'/poki-second-finale-route-full.js','utf8');
action=action.replace("capture('second-arena-entry');mark('gap-saw-run');",
  "capture('second-arena-entry');mark('gap-switch-back');");
action=action.replace("}else if(state==='gap-saw-run'){",` }else if(state==='gap-switch-back'){
    send('left',true);send('right',false);
    const under=rowMasks.find(r=>r.y===396)?.ranges.find(r=>
      r[0]<=pl.x+6&&r[1]>pl.x+6);
    if(under&&under[0]>0&&pl.x<=under[0]+36){
      release();capture('first-gap-back-stand');mark('gap-switch-wait');
    }
  }else if(state==='gap-switch-wait'){
    release();if(stateAge()>200){send('jump',true);mark('gap-switch-jump');}
  }else if(state==='gap-switch-jump'){
    send('jump',stateAge()<250);
    if(pl.y<=348){send('left',true);mark('gap-switch-flight');}
    if(stateAge()>700){release();capture('switch-no-takeoff');stop=true;}
  }else if(state==='gap-switch-flight'){
    send('left',true);if(stateAge()>300)send('jump',false);
    const under=rowMasks.find(r=>r.y===396)?.ranges.find(r=>
      r[0]<=pl.x+6&&r[1]>pl.x+6);
    if(under&&under[1]>=pl.x+18&&under[1]<pl.x+90){
      release();mark('gap-switch-land');
    }
  }else if(state==='gap-switch-land'){
    release();
    if(pl.y>=363&&pl.y<=369){
      release();capture('first-gap-back-land');mark('gap-switch-saw-low');
    }
  }else if(state==='gap-switch-saw-low'){
    release();
    const low=rowMasks.find(r=>r.y===324)?.ranges.some(r=>
      r[0]<pl.x&&r[1]>pl.x-150&&r[1]-r[0]>=30);
    if(low){capture('first-saw-low');mark('gap-switch-saw-clear');}
  }else if(state==='gap-switch-saw-clear'){
    release();
    const low=rowMasks.find(r=>r.y===324)?.ranges.some(r=>
      r[0]<pl.x&&r[1]>pl.x-150&&r[1]-r[0]>=30);
    if(!low&&stateAge()>150){capture('first-saw-rising');mark('gap-switch-press');}
  }else if(state==='gap-switch-press'){
    const under=rowMasks.find(r=>r.y===396)?.ranges.find(r=>
      r[0]<=pl.x+6&&r[1]>pl.x+6);
    const target=under&&under[1]-90;
    if(target!=null){
      steer(target);
      if(Math.abs(pl.x-target)<=9){
        release();capture('first-switch-stepped');mark('gap-switch-hold');
      }
    }
  }else if(state==='gap-switch-hold'){
    release();if(stateAge()>500){capture('first-switch-effect');mark('gap-saw-run');}
  }else if(state==='gap-saw-run'){`);
await fs.writeFile(root+'/poki-second-finale-first-switch-action.js',action);
const options=JSON.parse(await fs.readFile('/tmp/poki13-request.json','utf8'));
action=action.replaceAll("r.y===396","r.y===408");
await fs.writeFile(root+'/poki-second-finale-first-switch-action.js',action);
Object.assign(options,{tag:'poki2-final-first-switch-r104',
  action:root+'/poki-second-finale-first-switch-action.js',
  resetDomKey:true,duration:90000,every:20,frameClock:true,
  rowMasks:[108,144,180,216,252,288,324,360,380,384,390,392,396,408,432,468,504]});
await fs.writeFile('/tmp/poki13-request.json',JSON.stringify(options,null,2));
const script=await fs.readFile(root+'/poki-thirteenth-capture.mjs','utf8');
await new (Object.getPrototypeOf(async function(){}).constructor)('taskSpace',script)(taskSpace);
