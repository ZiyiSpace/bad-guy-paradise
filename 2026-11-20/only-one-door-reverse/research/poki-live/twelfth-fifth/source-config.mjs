const fs=await import('node:fs/promises');
const config={taskSpaceId:13,page:'p1',focusPoint:[625,400],domKeys:false,
  resetDomKey:true,
  arrowKeys:true,solidRgb:[78,13,105],floorY:540,
  platformScanTop:60,scanObjects:false,stopOnPrompt:false,every:20,
  outputDirectory:'/tmp/poki-twelfth5-raw/',tag:'poki2-twelfth5-native-maze-switch-r26',
  action:'/tmp/poki2-twelfth5-play.js',keyHeartbeat:false,duration:85000,
  doorScanTop:60,doorScanBottom:500,
  rowMasks:[60,90,105,120,150,180,210,234,246,249,252,255,264,270,285,288,
    306,321,324,327,330,336,354,360,378,396,402,420,432,450,468,486,504],
  allowTopLeftActor:true,allowTopRightActor:true};
await fs.writeFile('/tmp/poki16-lean-config.json',JSON.stringify(config));
const AsyncFunction=Object.getPrototypeOf(async function(){}).constructor;
await new AsyncFunction('taskSpace',await fs.readFile('/tmp/poki2-native-capture.mjs','utf8'))(taskSpace);
const p=(await taskSpace(13)).page('p1');
await p.mouse.move(230,50,{label:'pause fifth upper inspection'});
await p.mouse.click(230,50,{label:'pause fifth upper inspection'});
await p.evaluate(async()=>{for(let i=0;i<10;i++)await new Promise(requestAnimationFrame);});
console.log(await p.screenshot({path:'/tmp/poki-twelfth5-paused.png'}));
