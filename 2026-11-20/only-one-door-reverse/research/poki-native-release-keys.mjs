const task=await taskSpace(17),p=task.page('p1');
await p.cdp('Page.bringToFront');
const fs=await import('node:fs/promises');
const frames=[],walk=n=>{frames.push(n.frame);for(const c of n.childFrames||[])walk(c)};
walk((await p.cdp('Page.getFrameTree')).frameTree);
const f=frames.find(f=>f.url.includes('.gdn.poki.com/')&&f.url.includes('/index.html'));
if(!f)throw Error('Source iframe missing');
const {executionContextId}=await p.cdp('Page.createIsolatedWorld',{frameId:f.id,worldName:'native-visible-controller'});
const evaluate=async expression=>{
  const r=await p.cdp('Runtime.evaluate',{contextId:executionContextId,expression,returnByValue:true,awaitPromise:true});
  if(r.exceptionDetails)throw Error(JSON.stringify(r.exceptionDetails));
  return r.result.value;
};
await evaluate(await fs.readFile('/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research/poki-source-input-gate.js','utf8'));
for(const [code,key,n]of [['Space',' ',32],['ArrowUp','ArrowUp',38],['ArrowRight','ArrowRight',39],['ArrowLeft','ArrowLeft',37]]){
  await evaluate('window.__pokiSourceInputGate.allow='+JSON.stringify({code,type:'keyup'}));
  await p.cdp('Input.dispatchKeyEvent',{type:'keyUp',code,key,windowsVirtualKeyCode:n,nativeVirtualKeyCode:n});
}
console.log('Released all four source native controls');
