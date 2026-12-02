/* Observe only rendered black pixels. No game state or engine access. */
(function (root) {
  'use strict';
  function components(data, width, height, options) {
    options = options || {};
    var top = options.top === undefined ? 0 : options.top;
    var bottom = options.bottom === undefined ? height - 10 : options.bottom;
    var threshold = options.threshold === undefined ? 25 : options.threshold;
    var exclude = options.exclude || [[414, 0, 132, 36]];
    var visited = new Uint8Array(width * height);
    var queue = new Int32Array(width * height);
    var found = [];
    function black(index) {
      var i = index * 4;
      var px = index % width, py = Math.floor(index / width);
      for (var rect of exclude)
        if (px >= rect[0] && px < rect[0] + rect[2] &&
            py >= rect[1] && py < rect[1] + rect[3]) return false;
      return data[i] < threshold && data[i + 1] < threshold &&
        data[i + 2] < threshold && data[i + 3] !== 0;
    }
    for (var y = top; y < bottom; y++) for (var x = 0; x < width; x++) {
      var start = y * width + x;
      if (visited[start] || !black(start)) continue;
      var head = 0, tail = 1, left = x, right = x, up = y, down = y;
      queue[0] = start; visited[start] = 1;
      while (head < tail) {
        var at = queue[head++], ax = at % width, ay = Math.floor(at / width);
        left = Math.min(left, ax); right = Math.max(right, ax);
        up = Math.min(up, ay); down = Math.max(down, ay);
        for (var dy = -1; dy <= 1; dy++) for (var dx = -1; dx <= 1; dx++) {
          if (!dx && !dy) continue;
          var nx = ax + dx, ny = ay + dy;
          if (nx < 0 || nx >= width || ny < top || ny >= bottom) continue;
          var next = ny * width + nx;
          if (!visited[next] && black(next)) {
            visited[next] = 1; queue[tail++] = next;
          }
        }
      }
      found.push({x: left, y: up, w: right - left + 1,
        h: down - up + 1, pixels: tail});
    }
    return found;
  }
  function Tracker() {
    this.nextId = 0;
    this.tracks = [];
  }
  Tracker.prototype.read = function (data, width, height, time, options) {
    var blobs = components(data, width, height, options);
    var actors = blobs.filter(function (b) {
      return b.w >= 6 && b.w <= 28 && b.h >= 18 && b.h <= 36 && b.pixels >= 45;
    }).sort(function (a, b) { return a.y - b.y || a.x - b.x; });
    var previous = this.tracks.filter(function (t) { return time - t.at <= 700; });
    var pairs = [], matched = new Set(), used = new Set();
    actors.forEach(function (a, ai) {
      previous.forEach(function (p, pi) {
        var dx = a.x + a.w / 2 - p.x - p.w / 2;
        var dy = a.y + a.h / 2 - p.y - p.h / 2;
        var distance = Math.hypot(dx, dy);
        if (distance <= Math.min(150, 22 + (time - p.at) * 0.65))
          pairs.push({ai: ai, pi: pi, distance: distance});
      });
    });
    pairs.sort(function (a, b) { return a.distance - b.distance; });
    pairs.forEach(function (pair) {
      if (matched.has(pair.ai) || used.has(pair.pi)) return;
      actors[pair.ai].id = previous[pair.pi].id;
      matched.add(pair.ai); used.add(pair.pi);
    });
    var self = this;
    actors.forEach(function (a) {
      if (a.id === undefined) a.id = self.nextId++;
      a.at = time;
    });
    this.tracks = actors.concat(previous.filter(function (p, i) { return !used.has(i); }));
    return {actors: actors, fragments: blobs.filter(function (b) {
      return b.pixels >= 2 && !actors.some(function (a) {
        return a.x === b.x && a.y === b.y && a.w === b.w && a.h === b.h;
      });
    })};
  };
  var api = {components: components, Tracker: Tracker};
  if (typeof module === 'object' && module.exports) module.exports = api;
  else root.PokiVisibleActors = api;
})(typeof globalThis !== 'undefined' ? globalThis : this);
