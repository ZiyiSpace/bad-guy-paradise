const fs=await import('node:fs/promises');
const root='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research';
let action=await fs.readFile(root+'/poki-second-finale-first-switch-action.js','utf8');
action=action.replace("if(state==='start'){release();capture('entry');mark('left-approach');}",
  "if(state==='start'){release();capture('entry');mark('gap-switch-back');}");
await fs.writeFile(root+'/poki-second-finale-middle-switch-action.js',action);
const options=JSON.parse(await fs.readFile('/tmp/poki13-request.json','utf8'));
Object.assign(options,{tag:'poki2-final-middle-switch-r105',
  action:root+'/poki-second-finale-middle-switch-action.js',
  resetDomKey:false,duration:30000,every:20});
await fs.writeFile('/tmp/poki13-request.json',JSON.stringify(options,null,2));
const script=await fs.readFile(root+'/poki-thirteenth-capture.mjs','utf8');
await new (Object.getPrototypeOf(async function(){}).constructor)('taskSpace',script)(taskSpace);
