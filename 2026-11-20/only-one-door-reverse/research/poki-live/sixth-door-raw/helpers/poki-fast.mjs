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
  const out = '/tmp/' + tag + '.png';
  const r = await p.cdp('Page.captureScreenshot', {
    format: 'png', clip: { x: frameRect.x, y: frameRect.y, width: frameRect.width, height: frameRect.height, scale: 0.5 },
    captureBeyondViewport: false
  });
  await fs.writeFile(out, Buffer.from(r.data, 'base64'));
  const state = analyzePng(Buffer.from(r.data, 'base64'));
  state.ms = Date.now() - start;
  shotRecords.push({ tag, file: out, timestamp: Date.now(), frameRect, ...state });
  console.log({ tag, players: state.players, dots: state.dots.length, ms: state.ms });
  return state;
};
const pulse = async (name, ms) => {
  await key('keyDown', name); await wait(ms); await key('keyUp', name);
};
