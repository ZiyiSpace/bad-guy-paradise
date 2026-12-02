const fs = await import('node:fs/promises');
const root = '/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research';
const p = (await taskSpace(13)).page('p1'), frames = [];
await p.cdp('Page.bringToFront');
const collect = n => { frames.push(n.frame); for (const c of n.childFrames || []) collect(c); };
collect((await p.cdp('Page.getFrameTree')).frameTree);
const frame = frames.find(f => f.url.includes('.gdn.poki.com/') && f.url.includes('/index.html'));
if (!frame) throw Error('Visible game frame missing');
const { executionContextId } = await p.cdp('Page.createIsolatedWorld', {
  frameId: frame.id, worldName: 'native-visible-controller'
});
const evaluate = async expression => {
  const result = await p.cdp('Runtime.evaluate', { contextId: executionContextId,
    awaitPromise: true, returnByValue: true, expression });
  if (result.exceptionDetails) throw Error(JSON.stringify(result.exceptionDetails));
  return result.result.value;
};
for (const type of ['keyDown', 'keyUp']) {
  await evaluate('window.__pokiSourceInputGate.allow=' + JSON.stringify({
    code: 'Space', type: type === 'keyDown' ? 'keydown' : 'keyup'
  }));
  await p.cdp('Input.dispatchKeyEvent', { type, code: 'Space', key: ' ',
    windowsVirtualKeyCode: 32, nativeVirtualKeyCode: 32 });
  await evaluate('(async()=>{for(let i=0;i<4;i++)await new Promise(requestAnimationFrame)})()');
}
await fs.writeFile('/tmp/poki-third-entry.json', JSON.stringify({
  directory: 'third-third-door', tag: 'source-entry-3-3-1', frames: 90,
  solidRgb: [158, 120, 66]
}));
const script = await fs.readFile(root + '/poki-third-visible-entry.mjs', 'utf8');
await new (Object.getPrototypeOf(async function(){}).constructor)('taskSpace', script)(taskSpace);
