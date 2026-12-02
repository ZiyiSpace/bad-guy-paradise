import { inflateSync } from 'node:zlib';

export function analyzePng(png) {
  let width, height, channels;
  const chunks = [];
  for (let off = 8; off < png.length;) {
    const len = png.readUInt32BE(off);
    const type = png.toString('ascii', off + 4, off + 8);
    const data = png.subarray(off + 8, off + 8 + len);
    if (type === 'IHDR') {
      width = data.readUInt32BE(0); height = data.readUInt32BE(4);
      if (data[8] !== 8 || ![2, 6].includes(data[9])) throw Error('Unsupported PNG pixel format');
      channels = data[9] === 2 ? 3 : 4;
    }
    if (type === 'IDAT') chunks.push(data);
    off += len + 12;
  }
  const scan = inflateSync(Buffer.concat(chunks));
  const stride = width * channels;
  const pixels = new Uint8Array(stride * height);
  const paeth = (a, b, c) => {
    const p = a + b - c, pa = Math.abs(p - a), pb = Math.abs(p - b), pc = Math.abs(p - c);
    return pa <= pb && pa <= pc ? a : pb <= pc ? b : c;
  };
  for (let y = 0; y < height; y++) {
    const filter = scan[y * (stride + 1)];
    for (let x = 0; x < stride; x++) {
      const n = y * stride + x;
      const a = x >= channels ? pixels[n - channels] : 0;
      const b = y ? pixels[n - stride] : 0;
      const c = y && x >= channels ? pixels[n - stride - channels] : 0;
      const f = [0, a, b, (a + b) >> 1, paeth(a, b, c)][filter];
      if (f === undefined) throw Error('Unsupported PNG filter');
      pixels[n] = (scan[y * (stride + 1) + x + 1] + f) & 255;
    }
  }
  const result = { players: [], dots: [], solids: {} };
  for (const worldY of [180, 252, 254, 290, 324, 326, 362, 378, 396, 398, 432, 434, 468]) {
    const row = Math.min(height - 1, Math.round(worldY * height / 540));
    const spans = [];
    for (let x = 0; x < width;) {
      const solid = a => {
        const n = (row * width + a) * channels;
        return pixels[n] > 150 && pixels[n] < 235 && pixels[n + 1] > 50 && pixels[n + 1] < 120 && pixels[n + 2] < 65;
      };
      if (!solid(x)) { x++; continue; }
      const start = x;
      while (x < width && solid(x)) x++;
      if (x - start > 4) spans.push([+(start * 960 / width).toFixed(1), +(x * 960 / width).toFixed(1)]);
    }
    result.solids[worldY] = spans;
  }
  for (const kind of ['players', 'dots']) {
    const mask = new Uint8Array(width * height);
    const is = (x, y) => {
      const n = (y * width + x) * channels, r = pixels[n], g = pixels[n + 1], b = pixels[n + 2];
      return kind === 'players' ? Math.max(r, g, b) < 45 : r > 190 && r < 255 && g > 65 && g < 175 && b < 45;
    };
    const minY = Math.round(height * 65 / 470), maxY = Math.round(height * 390 / 470);
    for (let y = minY; y < maxY; y++) {
      for (let x = 0; x < width;) {
        if (!is(x, y)) { x++; continue; }
        const start = x;
        while (x < width && is(x, y)) x++;
        if (x - start <= 18 * width / 836) for (let a = start; a < x; a++) mask[y * width + a] = 1;
      }
    }
    for (let y = minY; y < maxY; y++) for (let x = 0; x < width; x++) {
      const n = y * width + x;
      if (!mask[n]) continue;
      let minx = x, maxx = x, miny = y, maxy = y;
      const stack = [n]; mask[n] = 0;
      while (stack.length) {
        const v = stack.pop(), a = v % width, b = Math.floor(v / width);
        minx = Math.min(minx, a); maxx = Math.max(maxx, a); miny = Math.min(miny, b); maxy = Math.max(maxy, b);
        for (const [c, d] of [[a - 1, b], [a + 1, b], [a, b - 1], [a, b + 1]]) {
          const next = d * width + c;
          if (c >= 0 && c < width && d >= minY && d < maxY && mask[next]) { mask[next] = 0; stack.push(next); }
        }
      }
      const w = (maxx - minx + 1) * 836 / width, h = (maxy - miny + 1) * 470 / height;
      if (kind === 'players' && w >= 4 && w <= 18 && h >= 15 && h <= 34) {
        result.players.push({ x: +(minx * 960 / width).toFixed(1), y: +(miny * 540 / height).toFixed(1), w, h });
      }
      if (kind === 'dots' && w >= 5 && w <= 15 && h >= 5 && h <= 15) {
        result.dots.push({ x: +((minx + maxx + 1) * 480 / width).toFixed(1), y: +((miny + maxy + 1) * 270 / height).toFixed(1) });
      }
    }
  }
  return result;
}
