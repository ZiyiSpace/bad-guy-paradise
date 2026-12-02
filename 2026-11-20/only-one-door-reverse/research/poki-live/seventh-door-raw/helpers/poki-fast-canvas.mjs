const p = (await taskSpace(6)).page('p1');
const fs = await import('node:fs/promises');
const { analyzePng } = await import('file:///tmp/poki-pixels.mjs');
const wait = ms => new Promise(r => setTimeout(r, ms));
const frameRect = await p.evaluate(() => document.querySelector('iframe').getBoundingClientRect().toJSON());
const shotRecords = [];
const codes = { right: ['ArrowRight', 'ArrowRight', 39], left: ['ArrowLeft', 'ArrowLeft', 37], jump: ['ArrowUp', 'ArrowUp', 38], space: ['Space', ' ', 32] };
const key = async (type, name) => {
  const [code, key, vk] = codes[name];
  await p.cdp('Input.dispatchKeyEvent', { type, code, key, windowsVirtualKeyCode: vk, nativeVirtualKeyCode: vk });
};
const fastShot = async tag => {
  const start = Date.now();
  await wait(25);
  const r = await p.cdp('Runtime.evaluate', {
    expression: `new Promise(resolve=>requestAnimationFrame(()=>{
      const source=document.querySelector('canvas');
      const copy=document.createElement('canvas');copy.width=960;copy.height=540;
      copy.getContext('2d').drawImage(source,0,0,960,540);
      resolve(copy.toDataURL('image/png'));
    }))`,
    contextId: executionContextId, awaitPromise: true, returnByValue: true
  });
  if(r.exceptionDetails)throw Error(JSON.stringify(r.exceptionDetails));
  const png=Buffer.from(r.result.value.split(',')[1],'base64');
  const out='/tmp/'+tag+'.png';
  await fs.writeFile(out,png);
  const state=analyzePng(png);
  state.ms=Date.now()-start;
  shotRecords.push({tag,file:out,timestamp:Date.now(),frameRect,pixelSource:'visible canvas at animation frame',...state});
  console.log({tag,players:state.players,dots:state.dots.length,ms:state.ms});
  return state;
};
const pulse=async(name,ms)=>{await key('keyDown',name);await wait(ms);await key('keyUp',name);};
