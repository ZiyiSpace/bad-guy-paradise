const fs=await import('node:fs/promises');
const root='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research';
const options={
  taskSpaceId:13,page:'p1',focusPoint:[625,400],
  tag:'poki3-third-continuous-r3',
  action:root+'/poki-third-third-action.js',
  directDomKeys:false,domKeys:true,resetDomKey:true,pauseAfter:false,
  nativeCdp:true,nativeJump:true,nativeBridge:true,keyHeartbeat:true,
  every:12,duration:30000,allowTopLeftActor:true,allowTopRightActor:true,
  solidRgb:[171,125,80],retryKey:false,shortRetry:true,
  frameClock:true,nativeOnly:true,noJumpHeartbeat:true,
  topDirection:'right',thirdLadder:false,bottomFoot:252,
  doorScanTop:0,
  rowMasks:[18,36,72,96,108,120,144,162,180,192,198,210,216,225,234,240,246,252,264,288,306,324,360,396,432,468,504],
  outputDirectory:root+'/poki-live/third-third/'
};
await fs.writeFile('/tmp/poki13-request.json',JSON.stringify(options,null,2));
const script=await fs.readFile(root+'/poki-thirteenth-capture.mjs','utf8');
await new (Object.getPrototypeOf(async function(){}).constructor)('taskSpace',script)(taskSpace);
