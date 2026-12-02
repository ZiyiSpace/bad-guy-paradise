const fs=await import('node:fs/promises');
const root='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research';
const original=await fs.readFile(root+'/poki-second-finale-route-full.js','utf8');
const action=original.replace("}else if(state==='forward'){\n    send('right',true);",` }else if(state==='forward'){
    const button=rowMasks.find(r=>r.y===392)?.ranges.find(r=>
      r[0]>pl.x+18&&r[1]-r[0]>=9&&r[1]-r[0]<=27);
    if(button){release();capture('first-button-ahead');mark('button-inspect');}
    else send('right',true);
  }else if(state==='button-inspect'){
    release();capture('first-button-wait');stop=true;
  }else if(state==='unused-forward'){
    send('right',true);`);
await fs.writeFile(root+'/poki-second-finale-button-inspection-action.js',action);
const options=JSON.parse(await fs.readFile('/tmp/poki13-request.json','utf8'));
Object.assign(options,{tag:'poki2-final-button-inspection-r98',
  action:root+'/poki-second-finale-button-inspection-action.js',
  resetDomKey:true,duration:40000,every:24,
  rowMasks:[108,144,180,216,252,288,324,360,380,384,390,392,396,432,468,504]});
await fs.writeFile('/tmp/poki13-request.json',JSON.stringify(options,null,2));
const script=await fs.readFile(root+'/poki-thirteenth-capture.mjs','utf8');
await new (Object.getPrototypeOf(async function(){}).constructor)('taskSpace',script)(taskSpace);
