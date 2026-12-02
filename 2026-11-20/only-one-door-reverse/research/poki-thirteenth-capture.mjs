// Reuse the native input / visible canvas recorder with an independent config.
const fs=await import('node:fs/promises');
const root='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse';
const config=JSON.parse(await fs.readFile('/tmp/poki13-request.json','utf8'));
const options=Object.assign({
  taskSpaceId:13,page:'p1',focusPoint:[625,400],domKeys:false,
  resetDomKey:true,solidRgb:[52,1,58],every:10,duration:18000,
  doorScanTop:80,doorScanBottom:530,
  rowMasks:[108,144,180,216,240,252,264,270,276,279,282,285,288,
    324,360,396,432,468,504],
  outputDirectory:root+'/research/poki-live/thirteenth-part-two/',
  allowTopLeftActor:false,allowTopRightActor:false
},config);
await fs.writeFile('/tmp/poki13-capture-config.json',JSON.stringify(options));
const gate=await fs.readFile(root+'/research/poki-source-input-gate.js','utf8');
let script=(await fs.readFile(root+'/research/poki-twelfth-fifth-capture-current.mjs','utf8'))
  .replace('/tmp/poki16-lean-config.json','/tmp/poki13-capture-config.json')
  .replace("const setKey=async(name,down)=>{",
    `const setKey=async(name,down)=>{
      const bridge=options.nativeBridge&&(!down||
        (await evaluate('window.__nativeVisibleController.current()')).startsWith('gap-'));
      if(options.directDomKeys&&!(options.nativeJump&&name==='jump')&&!bridge)return;
      if(options.nativeCdp){const key=keyNames[name],n={left:37,right:39,jump:38}[name];
        await evaluate('window.__pokiSourceInputGate.allow='+JSON.stringify({
          code:key,type:down?'keydown':'keyup'}));
        return p.cdp('Input.dispatchKeyEvent',{type:down?'keyDown':'keyUp',
          key,code:key,windowsVirtualKeyCode:n,nativeVirtualKeyCode:n});}`)
  .replace("const action=await fs.readFile(options.action,'utf8');",`
if(options.nativeCdp&&options.nativeReset){
  for(const [key,n]of [['ArrowLeft',37],['ArrowRight',39],['ArrowUp',38]])
    await p.cdp('Input.dispatchKeyEvent',{type:'keyUp',key,code:key,
      windowsVirtualKeyCode:n,nativeVirtualKeyCode:n});
  await p.cdp('Input.dispatchKeyEvent',{type:'keyDown',key:'r',code:'KeyR',
    windowsVirtualKeyCode:82,nativeVirtualKeyCode:82});
  await evaluate('(async()=>{for(let i=0;i<4;i++)await new Promise(requestAnimationFrame);})()');
  await p.cdp('Input.dispatchKeyEvent',{type:'keyUp',key:'r',code:'KeyR',
    windowsVirtualKeyCode:82,nativeVirtualKeyCode:82});
  await evaluate('(async()=>{for(let i=0;i<45;i++)await new Promise(requestAnimationFrame);})()');
}
const action=await fs.readFile(options.action,'utf8');`)
  .replace("const action=await fs.readFile(options.action,'utf8');",
    "await evaluate("+JSON.stringify(gate)+");\nawait evaluate(\"document.querySelector('canvas').focus()\");\nconst action=await fs.readFile(options.action,'utf8');")
  .replace("const action=await fs.readFile(options.action,'utf8');",`
if(options.retryKey)await evaluate(\`(async()=>{
  for(const [code,key,n] of [['ArrowLeft','ArrowLeft',37],['ArrowRight','ArrowRight',39],
    ['ArrowUp','ArrowUp',38],['Space',' ',32],['KeyW','w',87],['KeyA','a',65],['KeyD','d',68]])
    window.dispatchEvent(new KeyboardEvent('keyup',{code,key,keyCode:n,which:n,bubbles:true}));
  window.dispatchEvent(new KeyboardEvent('keydown',{code:'Space',key:' ',
    keyCode:32,which:32,bubbles:true}));
  for(let i=0;i<6;i++)await new Promise(requestAnimationFrame);
  window.dispatchEvent(new KeyboardEvent('keyup',{code:'Space',key:' ',
    keyCode:32,which:32,bubbles:true}));
  for(let i=0;i<35;i++)await new Promise(requestAnimationFrame);
})()\`);
const action=await fs.readFile(options.action,'utf8');`)
  .replace("for(let i=0;i<30;i++)await new Promise(requestAnimationFrame);",
    "for(let i=0;i<150;i++)await new Promise(requestAnimationFrame);")
  .replace("full.drawImage(small,0,0,960,540);",
    "full.clearRect(0,0,960,540);full.drawImage(source,0,0,960,540);")
  .replace("count++;ctx.drawImage(source,0,0,320,180);",
    "count++;ctx.clearRect(0,0,320,180);ctx.drawImage(source,0,0,320,180);")
  .replace("for(const name of step.held){","for(const name of step.held.filter(name=>name!=='jump'||options.nativeJump)){")
  .replace("if(options.directDomKeys&&held.has(key)!==!!down){",
    "if(options.directDomKeys&&!(options.nativeJump&&key==='jump')&&!(options.nativeBridge&&state.startsWith('gap-'))&&(held.has(key)!==!!down||down&&(key!=='jump'||stateAge()<150&&pl&&pl.y>=255))){")
  .replace("window.__nativeVisibleController={advance,",
    "window.__nativeVisibleController={advance,current:()=>state,")
  .replace("step.frame-refreshedAt>=30",
    "step.frame-refreshedAt>=(options.nativeBridge?10:30)")
  .replace("if(stop||!options.directDomKeys&&[...held].sort().join(',')!==previous)",
    "if(stop||(!options.directDomKeys||options.nativeJump)&&[...held].sort().join(',')!==previous)")
  .replace("held=new Set(),records=[],images=[];",
    `held=new Set(),records=[],images=[],inputAudit=[];
    const audit=e=>inputAudit.push({type:e.type,code:e.code,trusted:e.isTrusted,at:performance.now()});
    window.addEventListener('keydown',audit,true);window.addEventListener('keyup',audit,true);`)
  .replace("finish:()=>({state,records,images})",
    `finish:()=>{window.removeEventListener('keydown',audit,true);
      window.removeEventListener('keyup',audit,true);
      return{state,records,images,inputAudit,blockedExternalInput:window.__pokiSourceInputGate.log};}`)
  .replace("result.method=options.domKeys?",
    "result.method=options.nativeJump?(options.nativeBridge?'Ordinary native trusted jumps and gap direction; DOM direction elsewhere; visible canvas sampling only.':'Ordinary native trusted jumps and DOM direction; visible canvas sampling only.'):options.domKeys?")
  .replace("await evaluate(`(()=>{",`await evaluate(\`(async()=>{
    for(const [code,key,n] of [['ArrowLeft','ArrowLeft',37],['ArrowRight','ArrowRight',39],
      ['ArrowUp','ArrowUp',38],['Space',' ',32],['KeyW','w',87],['KeyA','a',65],['KeyD','d',68]])
      window.dispatchEvent(new KeyboardEvent('keyup',{code,key,keyCode:n,which:n,bubbles:true}));
    for(let i=0;i<12;i++)await new Promise(requestAnimationFrame);
  })()\`);
await evaluate(\`(()=>{`);
if(options.jumpFirst){
  script=script.replace("const keyNames={left:'ArrowLeft',right:'ArrowRight',jump:'ArrowUp'};",
    "const keyNames={jump:'ArrowUp',left:'ArrowLeft',right:'ArrowRight'};");
}
if(options.jumpKey==='Space'){
  script=script.replaceAll("jump:'ArrowUp'","jump:'Space'")
    .replaceAll("jump:38","jump:32")
    .replace("code,key:code,keyCode:num","code,key:code==='Space'?' ':code,keyCode:num");
}
if(options.frameClock){
  script=script.replace('stateAge=()=>performance.now()-arrivalTime,',
    'stateAge=()=>(count-arrivalFrame)*1000/30,');
}
if(options.nativeOnly){
  script=script.replace('while(!stop&&performance.now()-start<1000)',
    'while(!stop&&performance.now()-start<200)');
}
if(options.noJumpHeartbeat){
  script=script.replace("for(const name of step.held.filter(name=>name!=='jump'||options.nativeJump)){",
    "for(const name of step.held.filter(name=>name!=='jump')){");
}
script=script.replace('result.method=options.nativeJump?',
  "result.method=options.nativeOnly?'Ordinary native trusted keyboard throughout the recorded route; visible canvas sampling only. Reset method is specified separately in captureOptions.':options.nativeJump?");
if(options.shortRetry){
  script=script
    .replace('for(let i=0;i<6;i++)await new Promise(requestAnimationFrame);',
      'for(let i=0;i<2;i++)await new Promise(requestAnimationFrame);')
    .replace('for(let i=0;i<35;i++)await new Promise(requestAnimationFrame);',
      'for(let i=0;i<3;i++)await new Promise(requestAnimationFrame);')
    .replace('for(let i=0;i<12;i++)await new Promise(requestAnimationFrame);',
      'for(let i=0;i<3;i++)await new Promise(requestAnimationFrame);')
    .replace('for(let i=0;i<150;i++)await new Promise(requestAnimationFrame);',
      'for(let i=0;i<6;i++)await new Promise(requestAnimationFrame);');
}
if(options.visibleStarProbe){
  const probe=await fs.readFile(root+'/research/poki-visible-star-probe.js','utf8');
  script=script.replace('progress=[145,153,160,167,175]',
    'window.__visibleStars=('+probe+')(d,options);\nprogress=[145,153,160,167,175]')
    .replace('rowMasks,progress,door});',
      'rowMasks,progress,door,visibleStars:window.__visibleStars});');
}
if(options.upperAction){
  const upperAction=await fs.readFile(options.upperAction,'utf8');
  const prefixAction=await fs.readFile(options.action,'utf8');
  const combined=`if(state==='gap-route-move'&&window.__fourthSecondStep===11){
    release();capture('upper-route-entry');mark('gap-upper-walk');
  }
  if(!state.startsWith('gap-upper-')){${prefixAction}}
  if(state.startsWith('gap-upper-')){${upperAction}}`;
  script=script.replace(
    "const action=await fs.readFile(options.action,'utf8');",
    'const action='+JSON.stringify(combined)+';');
}
if(options.fifthLiftAction){
  const prefixAction=await fs.readFile(options.action,'utf8');
  const liftAction=await fs.readFile(options.fifthLiftAction,'utf8');
  const combined=`if(state==='gap-route-wait'&&window.__fourthSecondStep>=options.steps.length){
    release();capture('lift-route-entry');window.__fifthLiftStable=0;
    window.__fifthLiftTerrain='';mark('gap-lift-wait');
  }
  if(!state.startsWith('gap-lift-')&&!state.startsWith('gap-exit-')){${prefixAction}}
  if(state.startsWith('gap-lift-')||state.startsWith('gap-exit-')){${liftAction}}`;
  script=script.replace(
    "const action=await fs.readFile(options.action,'utf8');",
    'const action='+JSON.stringify(combined)+';');
}
if(options.columnExitAction){
  const prefixAction=await fs.readFile(options.action,'utf8');
  const exitAction=await fs.readFile(options.columnExitAction,'utf8');
  const combined=`${exitAction}
  if(!state.startsWith('gap-column-')){${prefixAction}}`;
  script=script.replace(
    "const action=await fs.readFile(options.action,'utf8');",
    'const action='+JSON.stringify(combined)+';');
}
if(options.leanUpper){
  script=script.replace("const action=await fs.readFile(options.action,'utf8');",
    "const action=(await fs.readFile(options.action,'utf8')).replaceAll(\"capture('terrain-changed');\",\"if(count%12===0)capture('terrain-changed');\");");
  script=script.replace("if(options.every&&count%options.every===0)capture('frame-'+count);",
    "if(options.every&&count%options.every===0)capture('frame-'+count);");
  script=script.replace("capture('terrain-changed');",
    "if(count%12===0)capture('terrain-changed');");
}
await new (Object.getPrototypeOf(async function(){}).constructor)('taskSpace',script)(taskSpace);
const nativePath=options.outputDirectory+options.tag+'-native-postcondition.png';
console.log(await (await taskSpace(13)).page('p1').screenshot({path:nativePath}));
await fs.copyFile(nativePath,'/tmp/poki13-current.png');
if(options.pauseAfter){
  const p=(await taskSpace(13)).page('p1'),frames=[];
  const collect=n=>{frames.push(n.frame);for(const c of n.childFrames||[])collect(c);};
  collect((await p.cdp('Page.getFrameTree')).frameTree);
  const f=frames.find(f=>f.url.includes('.gdn.poki.com/')&&f.url.includes('/index.html'));
  const {executionContextId}=await p.cdp('Page.createIsolatedWorld',{
    frameId:f.id,worldName:'native-visible-controller'
  });
  await p.cdp('Runtime.evaluate',{contextId:executionContextId,
    expression:'window.__pokiSourceInputGate?.restore()'});
  await p.mouse.click(230,50,{label:'pause source at checkpoint'});
  await p.cdp('Runtime.evaluate',{contextId:executionContextId,awaitPromise:true,
    expression:'(async()=>{for(let i=0;i<8;i++)await new Promise(requestAnimationFrame)})()'});
  await p.cdp('Runtime.evaluate',{contextId:executionContextId,expression:gate});
  console.log(await p.screenshot({path:options.outputDirectory+options.tag+'-paused.png'}));
}
