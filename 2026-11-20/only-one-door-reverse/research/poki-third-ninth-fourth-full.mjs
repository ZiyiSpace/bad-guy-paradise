const fs=await import('node:fs/promises');
const root='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research/';
const options={
  reset:true,nativeOnly:true,resumeAtStart:true,pauseAtEnd:true,requireTargets:true,
  tag:'poki3-ninth4-lower-return-r2',solidRgb:[145,23,35],captureMs:250,
  doorBox:[246,144,36,36],outputDirectory:root+'poki-live/third-ninth/',
  phases:[
    {keys:[],untilStanding:true,duration:4000,sampleMs:1},
    {keys:['ArrowLeft'],untilX:212,duration:4000,sampleMs:1},
    {keys:[],untilY:{to:360,compare:'gte'},duration:6000,sampleMs:1},
    {keys:['ArrowRight'],untilX:246,duration:4000,sampleMs:1},
    {keys:[],untilY:{to:275,compare:'lte',motion:'rising'},duration:6000,sampleMs:1},
    {keys:[],untilY:{to:360,compare:'gte',motion:'falling'},duration:6000,sampleMs:1},
    {keys:['ArrowRight'],untilX:570,duration:7000,sampleMs:1},
    {keys:[],untilY:{to:275,compare:'lte',motion:'rising'},duration:7000,sampleMs:1},
    {keys:[],untilY:{to:360,compare:'gte',motion:'falling'},duration:7000,sampleMs:1},
    {keys:['ArrowRight'],untilX:726,duration:6000,sampleMs:1},
    {keys:[],untilY:{to:190,compare:'lte',motion:'rising'},duration:7000,sampleMs:1},
    {keys:[],untilY:{to:360,compare:'gte',motion:'falling'},duration:7000,sampleMs:1},
    {keys:['ArrowLeft'],untilX:600,duration:7000,sampleMs:1},
    {keys:[],untilY:{to:275,compare:'lte',motion:'rising'},duration:7000,sampleMs:1},
    {keys:[],untilY:{to:360,compare:'gte',motion:'falling'},duration:7000,sampleMs:1},
    {keys:['ArrowLeft'],untilX:270,duration:7000,sampleMs:1},
    {keys:[],untilY:{to:275,compare:'lte',motion:'rising'},duration:7000,sampleMs:1},
    {keys:[],untilY:{to:360,compare:'gte',motion:'falling'},duration:7000,sampleMs:1},
    {keys:['ArrowLeft'],untilX:212,duration:5000,sampleMs:1},
    {keys:[],untilY:{to:190,compare:'lte',motion:'rising'},duration:7000,sampleMs:1},
    {keys:['ArrowRight'],untilX:258,duration:5000,sampleMs:1},
    {keys:[],duration:1200,sampleMs:1}
  ],screenshot:false
};
await fs.writeFile('/tmp/poki-seventh-probe.json',JSON.stringify(options));
const code=await fs.readFile(root+'poki-seventh-third-probe.mjs','utf8');
await new Function('taskSpace','return (async()=>{'+code+'})()')(taskSpace);
