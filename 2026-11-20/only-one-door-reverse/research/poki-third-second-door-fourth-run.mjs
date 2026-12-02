const fs=await import('node:fs/promises');
const root='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research';
const request=JSON.parse(await fs.readFile('/tmp/poki-fourth-stage-request.json','utf8'));
const options={
  taskSpaceId:13,page:'p1',focusPoint:[625,400],
  tag:request.tag,action:root+'/poki-third-second-door-fourth-action.js',
  directDomKeys:!!request.dom,domKeys:true,resetDomKey:request.reset!==false,pauseAfter:false,
  nativeCdp:!request.dom,nativeJump:!request.dom,nativeBridge:!request.dom,keyHeartbeat:!request.dom,
  every:24,duration:request.duration||12000,
  allowTopLeftActor:false,allowTopRightActor:false,
  solidRgb:[158,120,66],retryKey:false,shortRetry:true,
  frameClock:true,nativeOnly:!request.dom,noJumpHeartbeat:true,
  rowMasks:Array.from({length:30},(_,i)=>i*18),
  outputDirectory:root+'/poki-live/third-second-door/',
  routeMode:request.mode||'straight',jumpKey:request.jumpKey||'ArrowUp',
  jumpFirst:!!request.jumpFirst
};
await fs.writeFile('/tmp/poki13-request.json',JSON.stringify(options,null,2));
const script=await fs.readFile(root+'/poki-thirteenth-capture.mjs','utf8');
await new (Object.getPrototypeOf(async function(){}).constructor)('taskSpace',script)(taskSpace);
