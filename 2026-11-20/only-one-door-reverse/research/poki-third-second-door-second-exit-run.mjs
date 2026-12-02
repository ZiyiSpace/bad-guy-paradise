const fs=await import('node:fs/promises');
const root='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research';
const options=JSON.parse(await fs.readFile('/tmp/poki13-request.json','utf8'));
if(options.tag!=='poki3-second-door-second-native-r3')throw Error('Expected current second-stage checkpoint');
Object.assign(options,{
  tag:'poki3-second-door-second-native-r3-exit',resetDomKey:false,
  action:root+'/poki-third-second-door-left-action.js',duration:6000
});
await fs.writeFile('/tmp/poki13-request.json',JSON.stringify(options,null,2));
const script=await fs.readFile(root+'/poki-thirteenth-capture.mjs','utf8');
await new (Object.getPrototypeOf(async function(){}).constructor)('taskSpace',script)(taskSpace);
