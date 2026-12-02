const fs=await import('node:fs/promises');
const root='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research';
const options={
  taskSpaceId:13,page:'p1',focusPoint:[625,400],
  tag:'poki3-fifth-native-r2',action:root+'/poki-third-fifth-action.js',
  directDomKeys:false,domKeys:true,resetDomKey:true,pauseAfter:false,
  nativeCdp:true,nativeJump:true,nativeBridge:true,keyHeartbeat:true,
  every:24,duration:18000,allowTopLeftActor:false,allowTopRightActor:false,
  solidRgb:[171,125,80],retryKey:false,shortRetry:true,
  frameClock:true,nativeOnly:true,noJumpHeartbeat:true,
  visibleStarProbe:true,starTerrain:[[66,252,36,36],[858,216,36,42]],
  rowMasks:[54,108,144,180,216,234,252,288,324,360,396,414,432,468,504],
  outputDirectory:root+'/poki-live/third-fifth/'
};
await fs.writeFile('/tmp/poki13-request.json',JSON.stringify(options,null,2));
const script=await fs.readFile(root+'/poki-thirteenth-capture.mjs','utf8');
await new (Object.getPrototypeOf(async function(){}).constructor)('taskSpace',script)(taskSpace);
