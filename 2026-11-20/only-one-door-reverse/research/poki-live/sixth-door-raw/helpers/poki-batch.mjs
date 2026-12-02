const tree = (await p.cdp('Page.getFrameTree')).frameTree;
const frames = [];
const collectFrames = t => { frames.push(t.frame); for (const c of t.childFrames || []) collectFrames(c); };
collectFrames(tree);
const gameFrame = frames.find(f => f.url.includes('.gdn.poki.com/') && f.url.includes('/index.html'));
if (!gameFrame) throw Error('Visible game frame is missing');
const { executionContextId } = await p.cdp('Page.createIsolatedWorld', {
  frameId: gameFrame.id, worldName: 'keyboard-input-observation'
});
const sendKeys = async (type, names) => {
  const keys = names.map(n => codes[n]);
  const result = await p.cdp('Runtime.evaluate', {
    expression: `(() => { const target=document.querySelector('canvas')||document;
      ${JSON.stringify(keys)}.forEach(([code,key,keyCode]) => target.dispatchEvent(
        new KeyboardEvent(${JSON.stringify(type)},{code,key,keyCode,which:keyCode,bubbles:true})));
    })()`,
    contextId: executionContextId, returnByValue: true
  });
  if (result.exceptionDetails) throw Error(JSON.stringify(result.exceptionDetails));
};
const batch = async (names, ms) => {
  const keys = names.map(n => codes[n]);
  const expression = `(async () => {
    const keys = ${JSON.stringify(keys)};
    const target = document.querySelector('canvas') || document;
    const send = (type) => keys.forEach(([code,key,keyCode]) =>
      target.dispatchEvent(new KeyboardEvent(type,{code,key,keyCode,which:keyCode,bubbles:true})));
    send('keydown');
    await new Promise(r => setTimeout(r, ${ms}));
    send('keyup');
    return true;
  })()`;
  const result = await p.cdp('Runtime.evaluate', {
    expression, contextId: executionContextId, awaitPromise: true, returnByValue: true
  });
  if (result.exceptionDetails) throw Error(JSON.stringify(result.exceptionDetails));
};
