const fs=await import('node:fs/promises');
const root='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research/';
const options={
  reset:false,nativeOnly:true,resumeAtStart:true,pauseAtEnd:true,requireTargets:true,
  tag:'poki3-ninth5-outside-ascent-r1',solidRgb:[145,23,35],captureMs:150,
  doorBox:[66,72,36,36],outputDirectory:root+'poki-live/third-ninth/',
  phases:[
    {keys:['ArrowLeft'],untilX:42,duration:4000,sampleMs:1},
    {keys:[],untilY:{to:75,compare:'lte',motion:'rising'},duration:7000,sampleMs:1},
    {keys:['ArrowRight'],untilX:72,duration:4000,sampleMs:1},
    {keys:[],duration:1200,sampleMs:1}
  ],screenshot:false
};
await fs.writeFile('/tmp/poki-seventh-probe.json',JSON.stringify(options));
const code=await fs.readFile(root+'poki-seventh-third-probe.mjs','utf8');
await new Function('taskSpace','return (async()=>{'+code+'})()')(taskSpace);
