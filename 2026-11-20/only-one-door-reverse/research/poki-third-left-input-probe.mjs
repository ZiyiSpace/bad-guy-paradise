const fs = await import('node:fs/promises');
const p = (await taskSpace(13)).page('p1'), frames = [];
await p.cdp('Page.bringToFront');
const collect = n => { frames.push(n.frame); for (const c of n.childFrames || []) collect(c); };
collect((await p.cdp('Page.getFrameTree')).frameTree);
const frame = frames.find(f => f.url.includes('.gdn.poki.com/') && f.url.includes('/index.html'));
const { executionContextId } = await p.cdp('Page.createIsolatedWorld', {
  frameId: frame.id, worldName: 'native-visible-controller'
});
const evaluate = async expression => {
  const r = await p.cdp('Runtime.evaluate', { contextId: executionContextId,
    awaitPromise: true, returnByValue: true, expression });
  if (r.exceptionDetails) throw Error(JSON.stringify(r.exceptionDetails));
  return r.result.value;
};
await evaluate(`(async()=>{
  const key=(type,code,key,n)=>window.dispatchEvent(new KeyboardEvent(type,{
    code,key,keyCode:n,which:n,bubbles:true}));
  for(const [code,n] of [['ArrowLeft',37],['ArrowRight',39],['ArrowUp',38]])key('keyup',code,code,n);
  key('keydown','KeyR','r',82);
  for(let i=0;i<4;i++)await new Promise(requestAnimationFrame);
  key('keyup','KeyR','r',82);
  for(let i=0;i<45;i++)await new Promise(requestAnimationFrame);
})()`);
await evaluate(`window.__leftProbeEvents=[];
  for(const type of ['keydown','keyup'])window.addEventListener(type,e=>{
    window.__leftProbeEvents.push({type:e.type,code:e.code,key:e.key,keyCode:e.keyCode,which:e.which,trusted:e.isTrusted});
  },true)`);
await evaluate('window.__pokiSourceInputGate.allow={code:"KeyA",type:"keydown"}');
await p.keyboard.down('a');
await evaluate('(async()=>{for(let i=0;i<8;i++)await new Promise(requestAnimationFrame)})()');
await evaluate('window.__pokiSourceInputGate.allow={code:"KeyA",type:"keyup"}');
await p.keyboard.up('a');
const png = await evaluate(`(async()=>{
  await new Promise(requestAnimationFrame);
  const c=document.createElement('canvas');c.width=960;c.height=540;
  c.getContext('2d').drawImage(document.querySelector('canvas'),0,0,960,540);
  return c.toDataURL('image/png');
})()`);
const out='/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research/poki-live/third-third-door/left-letter-input-probe.png';
await fs.writeFile(out,Buffer.from(png.split(',')[1],'base64'));
console.log({path:out,events:await evaluate('window.__leftProbeEvents')});
