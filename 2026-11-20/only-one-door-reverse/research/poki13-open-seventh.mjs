const p=(await taskSpace(13)).page('p1');
await p.cdp('Page.bringToFront');
const frames=[];
const collect=n=>{frames.push(n.frame);for(const c of n.childFrames||[])collect(c);};
collect((await p.cdp('Page.getFrameTree')).frameTree);
const f=frames.find(f=>f.url.includes('.gdn.poki.com/')&&f.url.includes('/index.html'));
const {executionContextId}=await p.cdp('Page.createIsolatedWorld',{
  frameId:f.id,worldName:'native-visible-controller'});
await p.cdp('Runtime.evaluate',{contextId:executionContextId,
  expression:'window.__pokiSourceInputGate?.restore()'});
await p.cdp('Runtime.evaluate',{contextId:executionContextId,
  expression:"document.querySelector('canvas').focus()"});
// The completed stage advances the map highlight automatically.
// The highlighted door at527/248 is seventh;600/225 is the following eighth.
await p.mouse.move(625,450,{label:'focus highlighted seventh source door'});
await p.cdp('Input.dispatchKeyEvent',{type:'keyDown',key:' ',code:'Space',
  windowsVirtualKeyCode:32,nativeVirtualKeyCode:32});
await p.cdp('Runtime.evaluate',{contextId:executionContextId,awaitPromise:true,
  expression:'(async()=>{for(let i=0;i<6;i++)await new Promise(requestAnimationFrame)})()'});
await p.cdp('Input.dispatchKeyEvent',{type:'keyUp',key:' ',code:'Space',
  windowsVirtualKeyCode:32,nativeVirtualKeyCode:32});
await p.cdp('Runtime.evaluate',{contextId:executionContextId,awaitPromise:true,
  expression:'(async()=>{for(let i=0;i<24;i++)await new Promise(requestAnimationFrame)})()'});
const fs=await import('node:fs/promises');
const root='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research/poki-live/third-seventh-door';
await fs.mkdir(root,{recursive:true});
const result=await p.cdp('Runtime.evaluate',{contextId:executionContextId,returnByValue:true,
  expression:"(()=>{const c=document.createElement('canvas');c.width=960;c.height=540;c.getContext('2d').drawImage(document.querySelector('canvas'),0,0,960,540);return c.toDataURL('image/png')})()"});
await fs.writeFile(root+'/source-entry-3-7-1.png',Buffer.from(result.result.value.split(',')[1],'base64'));
console.log(await p.screenshot({path:'/tmp/poki13-seventh-entry.png'}));
