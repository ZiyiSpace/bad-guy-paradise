const fs=await import('node:fs/promises');
const root='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research/';
const options={
  reset:true,nativeOnly:true,resumeAtStart:true,pauseAtEnd:true,requireTargets:true,
  tag:'poki3-ninth5-complete-route-r2',solidRgb:[145,23,35],captureMs:200,
  doorBox:[66,72,36,36],outputDirectory:root+'poki-live/third-ninth/',
  phases:[
    {keys:[],untilStanding:true,duration:7000,sampleMs:1},
    {keys:[],untilFrames:30,duration:5000,sampleMs:1},
    {keys:['ArrowLeft'],untilX:630,duration:8000,sampleMs:1},
    {keys:['ArrowLeft'],untilX:330,duration:8000,sampleMs:1},
    {keys:[],untilStanding:true,duration:4000,sampleMs:1},
    {keys:[],untilFrames:20,duration:4000,sampleMs:1},
    {keys:['ArrowLeft'],untilX:42,duration:10000,sampleMs:1},
    {keys:[],untilStanding:true,duration:7000,sampleMs:1},
    {keys:[],untilY:{to:140,compare:'lte',motion:'rising'},duration:7000,sampleMs:1},
    {keys:['ArrowRight'],untilX:72,duration:6000,sampleMs:1},
    {keys:[],duration:1500,sampleMs:1}
  ],screenshot:false
};
await fs.writeFile('/tmp/poki-seventh-probe.json',JSON.stringify(options));
const code=await fs.readFile(root+'poki-seventh-third-probe.mjs','utf8');
await new Function('taskSpace','return (async()=>{'+code+'})()')(taskSpace);
