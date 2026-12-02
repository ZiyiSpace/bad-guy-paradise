const fs = await import('node:fs/promises');
const config = JSON.parse(await fs.readFile('/tmp/poki-source-visible-key.json', 'utf8'));
const p = (await taskSpace(13)).page('p1');
await p.cdp('Page.bringToFront');
const frames = [];
const collect = n => { frames.push(n.frame); for (const child of n.childFrames || []) collect(child); };
collect((await p.cdp('Page.getFrameTree')).frameTree);
const frame = frames.find(f => f.url.includes('.gdn.poki.com/') && f.url.includes('/index.html'));
if (!frame) throw Error('Visible source frame missing');
const { executionContextId } = await p.cdp('Page.createIsolatedWorld', {
  frameId: frame.id, worldName: 'native-visible-controller'
});
const evaluate = async expression => {
  const result = await p.cdp('Runtime.evaluate', { contextId: executionContextId,
    expression, awaitPromise: true, returnByValue: true });
  if (result.exceptionDetails) throw Error(JSON.stringify(result.exceptionDetails));
  return result.result.value;
};
for (const click of config.clicks || (config.click ? [{ point: config.click, frames: 4 }] : [])) {
  await evaluate('window.__pokiSourceInputGate.restore()');
  await p.mouse.click(click.point[0], click.point[1], { label: 'open source map control' });
  await evaluate(`(async()=>{for(let i=0;i<${click.frames || 4};i++)await new Promise(requestAnimationFrame)})()`);
  await evaluate(await fs.readFile('/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research/poki-source-input-gate.js', 'utf8'));
}
if (config.canvasPoint) {
  await evaluate(`(()=>{
    const canvas=document.querySelector('canvas'),rect=canvas.getBoundingClientRect();
    const x=rect.left+${config.canvasPoint[0]}*rect.width/960;
    const y=rect.top+${config.canvasPoint[1]}*rect.height/540;
    for(const type of ['mousedown','mouseup','click'])
      canvas.dispatchEvent(new MouseEvent(type,{bubbles:true,clientX:x,clientY:y,button:0,buttons:type==='mousedown'?1:0}));
  })()`);
}
for (const key of config.keys || []) {
  for (const down of [true, false]) {
    await evaluate('window.__pokiSourceInputGate.allow=' +
      JSON.stringify({ code: key.code, type: down ? 'keydown' : 'keyup' }));
    await p.cdp('Input.dispatchKeyEvent', { type: down ? 'keyDown' : 'keyUp',
      code: key.code, key: key.key, windowsVirtualKeyCode: key.number, nativeVirtualKeyCode: key.number });
    await evaluate('(async()=>{for(let i=0;i<4;i++)await new Promise(requestAnimationFrame)})()');
  }
}
const png = await evaluate(`(async()=>{
  for(let i=0;i<${config.frames || 45};i++)await new Promise(requestAnimationFrame);
  const c=document.createElement('canvas');c.width=960;c.height=540;
  c.getContext('2d').drawImage(document.querySelector('canvas'),0,0,960,540);
  return c.toDataURL('image/png');
})()`);
await fs.writeFile(config.path, Buffer.from(png.split(',')[1], 'base64'));
console.log({ path: config.path });
