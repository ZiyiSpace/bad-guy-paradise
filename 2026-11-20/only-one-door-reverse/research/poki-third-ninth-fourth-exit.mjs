const fs=await import('node:fs/promises');
const root='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research/';
const options={
  reset:false,nativeOnly:true,resumeAtStart:true,pauseAtEnd:true,requireTargets:true,
  tag:'poki3-ninth4-right-edge-exit-r1',solidRgb:[145,23,35],captureMs:120,
  doorBox:[678,144,36,36],outputDirectory:root+'poki-live/third-ninth/',
  phases:[
    {keys:['ArrowRight'],untilX:726,duration:6000,sampleMs:1},
    {keys:[],untilY:{to:190,compare:'lte',motion:'rising'},duration:7000,sampleMs:1},
    {keys:['ArrowLeft'],untilX:690,duration:5000,sampleMs:1},
    {keys:[],duration:1000,sampleMs:1}
  ],screenshot:false
};
await fs.writeFile('/tmp/poki-seventh-probe.json',JSON.stringify(options));
const code=await fs.readFile(root+'poki-seventh-third-probe.mjs','utf8');
await new Function('taskSpace','return (async()=>{'+code+'})()')(taskSpace);
