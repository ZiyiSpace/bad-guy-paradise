const fs=await import('node:fs/promises');
const root='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research';
const options={
  taskSpaceId:13,page:'p1',focusPoint:[625,400],
  tag:'poki3-second-door-first-native-r8-center-wait',action:root+'/poki-third-second-door-return-action.js',
  directDomKeys:false,domKeys:true,resetDomKey:true,pauseAfter:false,
  nativeCdp:true,nativeJump:true,nativeBridge:true,keyHeartbeat:true,
  every:24,duration:16000,allowTopLeftActor:false,allowTopRightActor:false,
  solidRgb:[158,120,66],retryKey:false,shortRetry:true,
  frameClock:true,nativeOnly:true,noJumpHeartbeat:true,
  rowMasks:Array.from({length:19},(_,i)=>216+i*18),
  outputDirectory:root+'/poki-live/third-second-door/'
};
await fs.writeFile('/tmp/poki13-request.json',JSON.stringify(options,null,2));
const script=await fs.readFile(root+'/poki-thirteenth-capture.mjs','utf8');
await new (Object.getPrototypeOf(async function(){}).constructor)('taskSpace',script)(taskSpace);
