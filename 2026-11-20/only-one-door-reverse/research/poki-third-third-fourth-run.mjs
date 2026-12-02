const fs = await import('node:fs/promises');
const root = '/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research';
const request = JSON.parse(await fs.readFile('/tmp/poki-third-third-fourth-request.json', 'utf8'));
const options = {
  taskSpaceId: 13, page: 'p1', focusPoint: [625, 400],
  tag: request.tag, action: root + '/poki-third-third-fourth-action.js',
  directDomKeys: false, domKeys: true, resetDomKey: request.reset === true,
  pauseAfter: false, nativeCdp: true, nativeJump: true, nativeBridge: true,
  keyHeartbeat: true, every: 24, duration: request.duration || 18000,
  allowTopLeftActor: false, allowTopRightActor: false,
  solidRgb: [200, 131, 93], retryKey: false, shortRetry: true,
  frameClock: true, nativeOnly: true, noJumpHeartbeat: true, jumpFirst: true,
  rowMasks: Array.from({ length: 60 }, (_, i) => i * 9),
  outputDirectory: root + '/poki-live/third-third-door/',
  routeMode: request.mode || 'left-probe', stage: 4
};
await fs.writeFile('/tmp/poki13-request.json', JSON.stringify(options, null, 2));
const script = await fs.readFile(root + '/poki-thirteenth-capture.mjs', 'utf8');
await new (Object.getPrototypeOf(async function(){}).constructor)('taskSpace', script)(taskSpace);
