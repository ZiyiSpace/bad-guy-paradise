const fs=await import('node:fs/promises');
const root='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research';
let action=await fs.readFile(root+'/poki-second-finale-route-full.js','utf8');
action=action.replaceAll('r.y===396','r.y===408');
await fs.writeFile(root+'/poki-second-finale-native-full-action.js',action);
const options=JSON.parse(await fs.readFile('/tmp/poki13-request.json','utf8'));
Object.assign(options,{tag:'poki2-final-native-full-r106',
  action:root+'/poki-second-finale-native-full-action.js',
  directDomKeys:false,domKeys:true,nativeOnly:true,
  resetDomKey:true,duration:90000,every:20});
await fs.writeFile('/tmp/poki13-request.json',JSON.stringify(options,null,2));
const script=await fs.readFile(root+'/poki-thirteenth-capture.mjs','utf8');
await new (Object.getPrototypeOf(async function(){}).constructor)('taskSpace',script)(taskSpace);
