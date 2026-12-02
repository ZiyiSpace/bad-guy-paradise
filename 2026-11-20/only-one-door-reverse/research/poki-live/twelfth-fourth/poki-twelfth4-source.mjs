const fs=await import('node:fs/promises'),task=await taskSpace(13),p=task.page('p1');
await p.cdp('Page.bringToFront');
for(const key of ['ArrowLeft','ArrowRight','ArrowUp'])await p.keyboard.up(key);
await p.mouse.click(625,400,{label:'focus fourth source room'});
const config={
  taskSpaceId:13,page:'p1',focusPoint:[625,400],domKeys:false,resetDomKey:true,arrowKeys:true,solidRgb:[78,13,105],
  floorY:540,platformScanTop:36,scanObjects:false,stopOnPrompt:false,every:20,
  outputDirectory:'/tmp/poki-twelfth4-raw/',tag:'poki2-twelfth4-native-return-dive-r13',
  action:'/tmp/poki2-twelfth4-play.js',keyHeartbeat:true,duration:55000,
  doorScanTop:60,doorScanBottom:420,
  rowMasks:[33,36,39,105,138,141,144,165,168,171,174,177,180,183,186,189,192,195,198,201,204,207,210,213,216,219,222,225,228,231,234,237,240,243,246,249,252,255,258,261,264,267,285,288,321,324,327,357,360,363,393,396,399,429,432,465,468],
  allowTopLeftActor:true,allowTopRightActor:true
};
await fs.writeFile('/tmp/poki16-lean-config.json',JSON.stringify(config));
const AsyncFunction=Object.getPrototypeOf(async function(){}).constructor;
await new AsyncFunction('taskSpace',await fs.readFile('/tmp/poki2-native-capture.mjs','utf8'))(taskSpace);
console.log(await p.screenshot({path:'/tmp/poki-twelfth4-after-run.png'}));
