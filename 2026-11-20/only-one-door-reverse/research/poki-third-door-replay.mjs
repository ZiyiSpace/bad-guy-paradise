const fs = await import('node:fs/promises');
const root = '/Users/bytedance/Desktop/card sum/card1/2026-11-20/only-one-door-reverse/research';
const request = JSON.parse(await fs.readFile('/tmp/poki-source-replay.json', 'utf8'));
const originals = {
  1: 'poki3-third-door-first-native-r9-column-push',
  2: 'poki3-third-door-second-native-r6-column-push',
  3: 'poki3-third-door-third-native-r6-double-drop',
  4: 'poki3-third-door-fourth-native-r4-button-route'
};
const original = JSON.parse(await fs.readFile(root + '/poki-live/third-third-door/' +
  originals[request.stage] + '.json', 'utf8'));
const options = { ...original.captureOptions, ...request.options,
  resetDomKey: false, tag: request.tag };
await fs.writeFile('/tmp/poki13-request.json', JSON.stringify(options, null, 2));
const script = await fs.readFile(root + '/poki-thirteenth-capture.mjs', 'utf8');
await new (Object.getPrototypeOf(async function(){}).constructor)('taskSpace', script)(taskSpace);
await fs.writeFile('/tmp/poki-source-visible-key.json', JSON.stringify({
  keys: [], frames: 90, path: root + '/poki-live/third-third-door/' + request.tag + '-settled-entry.png'
}));
const settled = await fs.readFile(root + '/poki-source-visible-key.mjs', 'utf8');
await new (Object.getPrototypeOf(async function(){}).constructor)('taskSpace', settled)(taskSpace);
