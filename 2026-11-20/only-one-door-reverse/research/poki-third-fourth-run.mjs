const fs=await import('node:fs/promises');
const root='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research';
const options={
  taskSpaceId:13,page:'p1',focusPoint:[625,400],
  tag:'poki3-fourth-continuous-r13',
  action:root+'/poki-third-fourth-action.js',
  directDomKeys:false,domKeys:true,resetDomKey:true,pauseAfter:false,
  nativeCdp:true,nativeJump:true,nativeBridge:true,keyHeartbeat:true,
  every:12,duration:25000,allowTopLeftActor:true,allowTopRightActor:true,
  solidRgb:[171,125,80],retryKey:false,shortRetry:true,
  frameClock:true,nativeOnly:true,noJumpHeartbeat:true,
  topDirection:'left',thirdLadder:false,bottomFoot:432,
  visibleStarProbe:true,
  starTerrain:[[0,0,102,468],[858,0,102,468],[138,144,720,6],
    [246,144,36,36],[642,144,36,36],[174,432,180,36],
    [426,432,72,36],[570,432,180,36],[822,396,36,72]],
  rowMasks:[18,36,72,96,108,120,126,132,138,144,162,180,198,216,234,252,264,288,306,324,360,384,396,408,414,420,426,432,468,504],
  outputDirectory:root+'/poki-live/third-fourth/'
};
await fs.writeFile('/tmp/poki13-request.json',JSON.stringify(options,null,2));
const script=await fs.readFile(root+'/poki-thirteenth-capture.mjs','utf8');
await new (Object.getPrototypeOf(async function(){}).constructor)('taskSpace',script)(taskSpace);
