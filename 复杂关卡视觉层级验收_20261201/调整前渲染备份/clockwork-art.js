/* 奇诡机械童话：仅绘制，不写入 Runtime、关卡或碰撞数据。所有尺寸为原画面坐标。 */
(function (root) {
  'use strict';
  var W = 960, H = 540, PERIOD = 1440;
  var C = {
    sky: '#728ebd', mist: '#b9c4da', cloud: '#fff0d6',
    stone: '#303c61', stoneLight: '#455477', mortar: '#273252',
    edge: '#dfbd89', gold: '#d8a14f', cream: '#fff0cf',
    danger: '#171e36', accent: '#c96749'
  };
  var layers = null, brick = null, patterns = new WeakMap(), pixelCache = new WeakMap();
  var reduced = typeof matchMedia === 'function' &&
    matchMedia('(prefers-reduced-motion: reduce)').matches;

  function canvas(w, h) {
    var c = document.createElement('canvas');
    c.width = w; c.height = h;
    return c;
  }
  function polygon(ctx, points, color) {
    ctx.beginPath();
    points.forEach(function (p, i) { if (i) ctx.lineTo(p[0], p[1]); else ctx.moveTo(p[0], p[1]); });
    ctx.closePath(); ctx.fillStyle = color; ctx.fill();
  }
  function circle(ctx, x, y, r, color) {
    ctx.beginPath(); ctx.arc(x, y, r, 0, Math.PI * 2); ctx.fillStyle = color; ctx.fill();
  }
  function line(ctx, points, color, width) {
    ctx.beginPath();
    points.forEach(function (p, i) { if (i) ctx.lineTo(p[0], p[1]); else ctx.moveTo(p[0], p[1]); });
    ctx.strokeStyle = color; ctx.lineWidth = width; ctx.stroke();
  }
  function gear(ctx, x, y, r, angle, color, rim) {
    ctx.save(); ctx.translate(x, y); ctx.rotate(angle);
    ctx.beginPath();
    for (var i = 0; i < 48; i++) {
      var a = (i + 0.5) * Math.PI / 24, n = i % 4;
      var radius = r * (n === 0 || n === 3 ? 0.85 : 1);
      if (i) ctx.lineTo(Math.cos(a) * radius, Math.sin(a) * radius);
      else ctx.moveTo(Math.cos(a) * radius, Math.sin(a) * radius);
    }
    ctx.closePath(); ctx.moveTo(r * 0.66, 0);
    ctx.arc(0, 0, r * 0.66, 0, Math.PI * 2, true);
    ctx.fillStyle = color; ctx.fill('evenodd');
    ctx.strokeStyle = rim || color; ctx.lineWidth = 1.2; ctx.stroke();
    for (var arm = 0; arm < 6; arm++) {
      ctx.rotate(Math.PI / 3);
      ctx.fillStyle = color; ctx.fillRect(r * 0.16, -r * 0.045, r * 0.54, r * 0.09);
    }
    circle(ctx, 0, 0, r * 0.23, color);
    circle(ctx, 0, 0, r * 0.07, rim || '#76819b');
    ctx.restore();
  }
  function arch(ctx, x, y, w, h, color) {
    ctx.beginPath(); ctx.moveTo(x, y + h); ctx.lineTo(x, y + w / 2);
    ctx.arc(x + w / 2, y + w / 2, w / 2, Math.PI, 0);
    ctx.lineTo(x + w, y + h); ctx.closePath(); ctx.fillStyle = color; ctx.fill();
  }
  function windowLight(ctx, x, y, w, h) {
    arch(ctx, x, y, w, h, '#eed2a4');
    ctx.fillStyle = '#8491b1'; ctx.fillRect(x + w / 2 - 1, y, 2, h);
    ctx.fillRect(x, y + h * 0.6, w, 2);
  }
  function spire(ctx, x, y, w, h, color) {
    ctx.fillStyle = color; ctx.fillRect(x, y + h * 0.47, w, h * 0.53);
    polygon(ctx, [[x - 3, y + h * 0.47], [x + w / 2, y], [x + w + 3, y + h * 0.47]], color);
    polygon(ctx, [[x + w / 2, y], [x + w + 3, y + h * 0.47],
      [x + w / 2, y + h * 0.47]], '#7483a332');
    line(ctx, [[x - 3, y + h * 0.47], [x + w + 3, y + h * 0.47]], '#d4bc9666', 2);
    line(ctx, [[x + w / 2, y - 8], [x + w / 2, y + 5]], '#d5b27c', 1.5);
    circle(ctx, x + w / 2, y - 8, 2, '#e8c58b');
    if (w > 12) windowLight(ctx, x + w * 0.33, y + h * 0.6, w * 0.34, h * 0.21);
  }
  function castle(ctx, x, y, scale) {
    ctx.save(); ctx.translate(x, y); ctx.scale(scale, scale);
    var col = '#8998b7';
    polygon(ctx, [[-44, 20], [41, 19], [31, 53], [10, 68], [0, 106], [-12, 67], [-30, 48]], '#a4aec6');
    polygon(ctx, [[-44, 20], [7, 23], [0, 106], [-12, 67], [-30, 48]], '#94a1be');
    ctx.fillStyle = col; ctx.fillRect(-39, -12, 78, 40);
    spire(ctx, -34, -44, 17, 63, col);
    spire(ctx, -10, -75, 22, 94, col);
    spire(ctx, 21, -35, 14, 54, col);
    windowLight(ctx, -7, -9, 11, 22); windowLight(ctx, 19, 5, 9, 13);
    ctx.fillStyle = '#bdc3ce'; ctx.fillRect(-44, 19, 88, 5);
    for (var i = 0; i < 5; i++) {
      ctx.fillStyle = '#aeb6c8'; ctx.fillRect(-42 + i * 18, 14, 7, 7);
    }
    line(ctx, [[-29, 37], [-12, 48], [-9, 67]], '#d1c9bd55', 1.2);
    ctx.restore();
  }
  function cloud(ctx, x, y, w, h, color) {
    ctx.save(); ctx.translate(x, y);
    ctx.beginPath(); ctx.moveTo(-w * 0.5, h * 0.4);
    ctx.bezierCurveTo(-w * 0.7, -h * 0.2, -w * 0.4, -h * 0.72, -w * 0.23, -h * 0.36);
    ctx.bezierCurveTo(-w * 0.18, -h * 1.05, w * 0.24, -h * 1.05, w * 0.28, -h * 0.36);
    ctx.bezierCurveTo(w * 0.62, -h * 0.64, w * 0.72, h * 0.13, w * 0.5, h * 0.4);
    ctx.closePath(); ctx.fillStyle = color; ctx.fill();
    ctx.restore();
  }
  function clockTower(ctx, x, y) {
    ctx.save(); ctx.translate(x, y);
    var col = '#7f8cad';
    // Large arches are holes in the scenery layer, rather than playable surfaces.
    ctx.fillStyle = col; ctx.fillRect(-91, -28, 182, 388);
    ctx.fillStyle = '#8c98b6'; ctx.fillRect(-68, -28, 21, 388);
    ctx.fillRect(54, -28, 21, 388);
    ctx.globalCompositeOperation = 'destination-out';
    arch(ctx, -42, 132, 84, 143, '#000');
    arch(ctx, -43, 288, 86, 118, '#000');
    ctx.globalCompositeOperation = 'source-over';
    // Shallow brickwork and narrow buttresses remain in the distant scenery.
    for (var row = 0; row < 16; row++) {
      var by = -14 + row * 23;
      for (var col = -3; col < 3; col++) {
        var bx = col * 30 + (row % 2 ? 15 : 0);
        if (by > 129 && Math.abs(bx) < 48) continue;
        ctx.fillStyle = row % 3 ? '#b2b8c51c' : '#63759522';
        ctx.fillRect(bx, by, 26, 2);
      }
    }
    ctx.fillStyle = '#9ba6bf'; ctx.fillRect(-99, 72, 9, 264);
    ctx.fillRect(91, 72, 9, 264);
    // Two adjoining arcades break up the single tower silhouette.
    ctx.fillStyle = '#92a0bd'; ctx.fillRect(-240, 221, 142, 121);
    ctx.globalCompositeOperation = 'destination-out';
    arch(ctx, -226, 237, 49, 113, '#000'); arch(ctx, -163, 237, 49, 113, '#000');
    ctx.globalCompositeOperation = 'source-over';
    ctx.fillStyle = '#d2bb99'; ctx.fillRect(-245, 217, 147, 4);
    for (var i = 0; i < 7; i++) {
      ctx.fillStyle = '#a8b1c5'; ctx.fillRect(-240 + i * 22, 211, 8, 7);
    }
    spire(ctx, -224, 148, 23, 73, '#91a0bd');
    spire(ctx, -173, 113, 25, 106, '#92a1bf');
    ctx.fillStyle = '#8794b2'; ctx.fillRect(-150, 209, 300, 16);
    ctx.fillRect(-127, 328, 257, 12);
    ctx.fillStyle = '#cfb594'; ctx.fillRect(-152, 206, 304, 4);
    ctx.fillRect(-129, 326, 260, 3);
    spire(ctx, -125, 4, 28, 197, '#8e9bbb');
    spire(ctx, 106, 40, 27, 170, '#8694b3');
    spire(ctx, -66, -97, 34, 118, col);
    spire(ctx, 34, -122, 38, 147, col);
    spire(ctx, -15, -144, 28, 167, '#8390af');
    for (var side of [-1, 1]) {
      windowLight(ctx, side < 0 ? -84 : 61, 98, 17, 37);
      windowLight(ctx, side < 0 ? -120 : 110, 143, 14, 25);
    }
    gear(ctx, -106, 283, 82, 0.15, '#9eacc4', '#d5c4b3');
    circle(ctx, 0, 30, 91, '#7483a7');
    for (var block = 0; block < 20; block++) {
      ctx.save(); ctx.translate(0, 30); ctx.rotate(block * Math.PI / 10);
      polygon(ctx, [[-8, -94], [8, -94], [8, -87], [-8, -87]],
        block % 3 ? '#aab3c6' : '#c6b59b');
      ctx.restore();
    }
    circle(ctx, 0, 30, 84, '#d7b882');
    circle(ctx, 0, 30, 77, '#f7e3bf');
    circle(ctx, -6, 25, 71, '#fbe8c9');
    ctx.save(); ctx.translate(0, 30);
    for (var i = 0; i < 12; i++) {
      ctx.save(); ctx.rotate(i * Math.PI / 6);
      ctx.fillStyle = '#b49d85'; ctx.fillRect(-2, -65, 4, 11);
      ctx.restore();
    }
    line(ctx, [[-28, -20], [0, 0], [32, -42]], '#7c8caa', 6);
    circle(ctx, 0, 0, 7, '#8493af'); circle(ctx, 0, 0, 2, '#e7c997');
    ctx.restore();
    // Buttresses and warm roof rims.
    line(ctx, [[-97, 125], [-97, -37], [0, -70], [96, -37], [96, 125]], '#a9b2c6', 6);
    line(ctx, [[-87, -35], [0, -65], [86, -35]], '#dec196', 2);
    // A visible pendulum gives the architecture a mechanical identity.
    line(ctx, [[0, 144], [0, 208]], '#c8b591', 3);
    circle(ctx, 0, 213, 10, '#cbb596'); circle(ctx, -2, 210, 5, '#e9d3ab');
    windowLight(ctx, -73, 265, 15, 30); windowLight(ctx, 59, 265, 15, 30);
    ctx.restore();
  }
  function createLayers() {
    // The original death shake can translate the whole scene. Overscan avoids
    // stale/transparent strips at the canvas edge without changing the camera.
    var sky = canvas(W + 60, H + 60), s = sky.getContext('2d');
    var g = s.createLinearGradient(0, 30, 0, H + 30);
    g.addColorStop(0, '#657fb5'); g.addColorStop(0.5, '#94acd0'); g.addColorStop(1, '#d9d6d8');
    s.fillStyle = g; s.fillRect(0, 0, W + 60, H + 60);
    g = s.createRadialGradient(180, 260, 0, 180, 260, 440);
    g.addColorStop(0, '#f4e6d530'); g.addColorStop(1, '#f4e6d500');
    s.fillStyle = g; s.fillRect(0, 0, W + 60, H + 60);
    // Deterministic paper grain; generated once, never on the animation loop.
    for (var i = 0; i < 7000; i++) {
      var x = (i * 137.17) % (W + 60), y = (i * 61.73) % (H + 60);
      s.fillStyle = i % 2 ? '#fff8e904' : '#26376104'; s.fillRect(x, y, 1, 1);
    }
    var skyline = canvas(PERIOD, 700), b = skyline.getContext('2d');
    clockTower(b, 915, 93);
    castle(b, 491, 235, 0.78); castle(b, 1256, 258, 0.67);
    castle(b, 299, 348, 0.48);
    gear(b, 140, 445, 102, 0.12, '#96a5bf', '#c0bebc');
    gear(b, 292, 509, 63, 0.3, '#acb4c8', '#d1c4b1');
    // Distant aqueduct.
    b.fillStyle = '#9ba7c1'; b.fillRect(580, 370, 300, 92);
    b.globalCompositeOperation = 'destination-out';
    for (var a = 0; a < 3; a++) arch(b, 598 + a * 94, 383, 69, 93, '#000');
    b.globalCompositeOperation = 'source-over';
    b.fillStyle = '#c8bba9'; b.fillRect(576, 368, 308, 4);
    spire(b, 598, 313, 22, 58, '#99a5c0');
    var farClouds = canvas(PERIOD, 700), f = farClouds.getContext('2d');
    for (var c = 0; c < 12; c++) {
      cloud(f, c * 134, 470 + Math.sin(c * 1.4) * 40, 250, 142, '#d9dbe3');
      cloud(f, c * 134 + 15, 527 + Math.cos(c * 1.3) * 31, 252, 153, '#eee6dc');
    }
    cloud(f, 390, 155, 91, 23, '#ffedce'); cloud(f, 1187, 112, 113, 30, '#efe8dc');
    var nearClouds = canvas(PERIOD, 700), n = nearClouds.getContext('2d');
    for (var c = 0; c < 10; c++) {
      cloud(n, c * 165, 564 + Math.sin(c * 1.8) * 53, 284, 162, '#f4dfc5');
      cloud(n, c * 165 + 16, 550 + Math.sin(c * 1.8) * 53, 277, 154, C.cloud);
    }
    cloud(n, 233, 404, 277, 189, '#f5dfc2');
    cloud(n, 230, 392, 262, 181, '#ffefd5');
    cloud(n, 126, 341, 227, 181, '#f3dec5');
    cloud(n, 119, 332, 217, 174, '#ffefd5');
    cloud(n, 1060, 408, 268, 186, '#f5dfc2');
    cloud(n, 1052, 395, 257, 180, '#fff0d6');
    cloud(n, 1209, 310, 255, 188, '#f7e1c5');
    cloud(n, 1212, 300, 246, 181, '#fff0d6');
    // Thin paper folds sit inside the clouds, never across playable terrain.
    line(n, [[34, 387], [65, 377], [91, 382]], '#dcbf9a44', 1.2);
    line(n, [[1002, 466], [1034, 455], [1053, 458]], '#dcbf9a44', 1.2);
    return { sky: sky, skyline: skyline, far: farClouds, near: nearClouds };
  }
  function repeat(ctx, image, offsetX, offsetY) {
    var x = ((offsetX % PERIOD) + PERIOD) % PERIOD;
    ctx.drawImage(image, x - PERIOD, offsetY);
    ctx.drawImage(image, x, offsetY);
  }
  function drawBackground(ctx, rt, time) {
    if (!layers) layers = createLayers();
    ctx.save();
    ctx.drawImage(layers.sky, -30, -30);
    var x = rt.level.horizontalScroll ? (rt.cameraOffsetX || 0) :
      rt.level.scrollX ? Math.max(0, rt.player.x - W * 0.46) : 0;
    var y = rt.level.verticalScroll ? (rt.cameraOffsetY || 0) : 0;
    var drift = reduced ? 0 : Math.sin(time * 0.045) * 5;
    repeat(ctx, layers.skyline, -170 - x * 0.09, Math.max(-65, Math.min(65, y * 0.05)));
    repeat(ctx, layers.far, -150 - x * 0.13 + drift, Math.max(-45, Math.min(45, y * 0.08)));
    repeat(ctx, layers.near, -175 - x * 0.21 - drift, Math.max(-50, Math.min(50, y * 0.12)));
    ctx.restore();
  }
  function banner(ctx, x, y, w, h, phase) {
    var sway = reduced ? 0 : Math.sin(phase) * 1.2;
    polygon(ctx, [[x, y], [x + w, y], [x + w - 1 + sway, y + h - 12],
      [x + w * 0.51 + sway, y + h], [x + 2, y + h - 12]], '#a84f3e');
    polygon(ctx, [[x + 2, y + 2], [x + w - 2, y + 2], [x + w - 4 + sway, y + h - 14],
      [x + w * 0.51 + sway, y + h - 3], [x + 4, y + h - 14]], C.accent);
    ctx.fillStyle = '#e9bf7b'; ctx.fillRect(x, y, w, 5);
    // Simple clockwork crown emblem, restrained to the face of the wall.
    var cy = y + h * 0.42;
    polygon(ctx, [[x + w * 0.2, cy - 5], [x + w * 0.34, cy],
      [x + w * 0.5, cy - 10], [x + w * 0.66, cy], [x + w * 0.8, cy - 5],
      [x + w * 0.72, cy + 8], [x + w * 0.28, cy + 8]], '#efd09a');
    ctx.fillStyle = '#f8d6a644'; ctx.fillRect(x + 4, y + 9, 1, Math.max(0, h - 27));
  }
  function lantern(ctx, x, y, length) {
    line(ctx, [[x, y], [x, y + length]], '#8990a7', 2);
    var ly = y + length;
    polygon(ctx, [[x - 13, ly + 8], [x, ly - 6], [x + 13, ly + 8]], '#78829d');
    ctx.fillStyle = '#697797'; ctx.fillRect(x - 11, ly + 8, 22, 28);
    ctx.fillStyle = '#f4d398'; ctx.fillRect(x - 7, ly + 11, 14, 21);
    line(ctx, [[x - 2, ly + 10], [x - 2, ly + 34]], '#7b8199', 2);
    ctx.fillStyle = '#8c91a7'; ctx.fillRect(x - 14, ly + 35, 28, 4);
  }
  function decorations(ctx, rt, time) {
    var matrix = ctx.getTransform(), count = 0;
    var solids = rt.solidPlatforms();
    for (var i = 0; i < solids.length && count < 4; i++) {
      var p = solids[i];
      // Respect concealment, pit cuts and special measured silhouettes.
      if (p.concealed || p.w < 90 || p.h < 82 || p.alpha <= 0.12 ||
          p.kind === 'invisible' || p.kind === 'companion' || p.kind === 'falling-body' ||
          rt.level.referencePlatformPixels && rt.level.referencePlatformPixels[p.id]) continue;
      var visibleHeight = rt.level.referencePlatformHeights && rt.level.referencePlatformHeights[p.id];
      var h = visibleHeight === undefined ? p.h : visibleHeight;
      var left = Math.max(p.x + 12, 12 - matrix.e);
      var right = Math.min(p.x + p.w - 12, W - 12 - matrix.e);
      var top = Math.max(p.y + 20, 80 - matrix.f);
      var bottom = Math.min(p.y + h - 12, H - 8 - matrix.f);
      if (right - left < 65 || bottom - top < 60) continue;
      ctx.save(); ctx.beginPath(); ctx.rect(p.x + 3, p.y + 12, p.w - 6, h - 15); ctx.clip();
      var w = right - left, cy = top + Math.min(60, (bottom - top) * 0.48);
      if (w >= 250) {
        // Large gears are flush wall reliefs, visibly dimmer than lethal saws.
        var r = Math.min(67, (bottom - top) * 0.4);
        gear(ctx, left + w * 0.25, cy, r, reduced ? 0.1 : time * 0.035,
          '#64718b66', '#bdab934f');
        gear(ctx, left + w * 0.25 + r * 1.25, cy + r * 0.63, r * 0.5,
          reduced ? 0.2 : -time * 0.07, '#77819755', '#bdab9340');
        banner(ctx, left + w * 0.67, top + 3, 38, Math.min(83, bottom - top - 5), time * 0.7);
        if (count === 0 && bottom - top > 105) lantern(ctx, right - 44, top - 10, 29);
      } else if (w > 110) {
        banner(ctx, left + w * 0.5 - 16, top, 32, Math.min(72, bottom - top), time * 0.7);
      } else {
        gear(ctx, left + w * 0.5, cy, Math.min(27, w * 0.35), 0.2, '#79849866', '#b6a58740');
      }
      ctx.restore(); count++;
    }
  }
  function hudColor(color) {
    if (color === '#fcf965' || color === '#af9af5') return C.cream;
    if (color === '#6d1102' || color === '#320f70') return '#b55b43';
    return '#643e37';
  }
  function sceneryColor(color) {
    var p = rgb(color);
    if (!p) return color;
    var light = (Math.max.apply(null, p) + Math.min.apply(null, p)) / 510;
    var warm = p[0] >= p[2] && p[1] >= p[2] || p[1] > p[0] && p[1] > p[2];
    var low = warm ? [74, 66, 73] : [52, 66, 98];
    var high = warm ? [255, 238, 207] : [216, 218, 228];
    return 'rgb(' + low.map(function (n, i) {
      return Math.round(n + (high[i] - n) * light);
    }).join(',') + ')';
  }

  function brickPattern(ctx) {
    if (!brick) {
      brick = canvas(144, 96);
      var b = brick.getContext('2d');
      b.fillStyle = C.mortar; b.fillRect(0, 0, 144, 96);
      var swatches = ['#374467', '#3c496c', '#334061', '#404b6c', '#354363', '#39466a'];
      for (var row = 0; row < 4; row++) {
        var shift = row % 2 ? 24 : 0;
        for (var col = -1; col < 4; col++) {
          var x = col * 48 + shift, y = row * 24;
          polygon(b, [[x + 2, y + 2], [x + 44, y + 1], [x + 46, y + 5],
            [x + 46, y + 21], [x + 3, y + 22], [x + 1, y + 18]], swatches[(row * 3 + col + 8) % swatches.length]);
          line(b, [[x + 4, y + 3], [x + 43, y + 2]], '#6f7b9133', 1);
          b.fillStyle = '#1c294b33'; b.fillRect(x + 5, y + 20, 37, 2);
          if ((col + row) % 3 === 0) {
            polygon(b, [[x + 35, y + 1], [x + 39, y + 1], [x + 37, y + 4]], '#1e2d4c66');
            line(b, [[x + 15, y + 5], [x + 14, y + 10], [x + 18, y + 12]], '#16264040', 0.7);
          }
          if (row % 2 && col % 2) {
            b.fillStyle = '#7b869324'; b.fillRect(x + 5, y + 14, 14, 2);
          }
        }
      }
      for (var i = 0; i < 1400; i++) {
        b.fillStyle = i % 3 ? '#b4bad70a' : '#10213c12';
        b.fillRect((i * 71.7) % 144, (i * 17.39) % 96, 1, 1);
      }
    }
    if (!patterns.has(ctx)) patterns.set(ctx, ctx.createPattern(brick, 'repeat'));
    return patterns.get(ctx);
  }
  function fillStone(ctx) { ctx.fillStyle = brickPattern(ctx) || C.stone; }
  function platform(ctx, x, y, w, h, bottomTrim) {
    if (w <= 0 || h <= 0) return;
    ctx.save();
    ctx.beginPath(); ctx.rect(x, y, w, h); ctx.clip();
    fillStone(ctx); ctx.fillRect(x, y, w, h);
    var g = ctx.createLinearGradient(0, y, 0, y + Math.min(h, 160));
    g.addColorStop(0, '#b0bbd51a'); g.addColorStop(1, '#14203e45');
    ctx.fillStyle = g; ctx.fillRect(x, y, w, h);
    var cap = h <= 9 ? Math.min(2, h) : Math.min(8, h * 0.22);
    var capY = bottomTrim ? y + h - cap : y;
    ctx.fillStyle = C.edge; ctx.fillRect(x, capY, w, cap);
    ctx.fillStyle = '#fff2d0a6'; ctx.fillRect(x, capY, w, Math.min(1.5, cap));
    ctx.fillStyle = '#b18b6555'; ctx.fillRect(x, capY + cap - 2, w, 2);
    ctx.strokeStyle = '#8d745f85'; ctx.lineWidth = 1;
    for (var tile = Math.floor(x / 38) * 38; tile < x + w; tile += 38) {
      line(ctx, [[tile, capY + 1], [tile + 1, capY + cap - 1]], '#99795988', 1);
    }
    // Edge shading stays strictly inside the existing collision rectangle.
    ctx.fillStyle = '#101d3b40'; ctx.fillRect(x, y + cap, 1, h - cap);
    ctx.fillRect(x + w - 1, y + cap, 1, h - cap);
    ctx.restore();
  }
  function rgb(value) {
    if (!value || !/^#[0-9a-f]{6}$/i.test(value)) return null;
    return [parseInt(value.slice(1, 3), 16), parseInt(value.slice(3, 5), 16), parseInt(value.slice(5, 7), 16)];
  }
  function coverage(color, original) {
    if (!color || color === original.solid) return 1;
    if (color === 'background' || color === original.background) return 0;
    var p = rgb(color), bg = rgb(original.background), fg = rgb(original.solid);
    if (!p || !bg || !fg) return 1;
    var dot = 0, length = 0;
    for (var i = 0; i < 3; i++) {
      dot += (p[i] - bg[i]) * (fg[i] - bg[i]); length += Math.pow(fg[i] - bg[i], 2);
    }
    return Math.max(0, Math.min(1, length ? dot / length : 1));
  }
  function pixels(ctx, bands, x, y, type, original) {
    if (!bands || !bands.length) return;
    var key = type + original.background + original.solid;
    var entries = pixelCache.get(bands);
    if (!entries) { entries = Object.create(null); pixelCache.set(bands, entries); }
    var asset = entries[key];
    if (!asset) {
      var left = Infinity, top = Infinity, right = -Infinity, bottom = -Infinity;
      bands.forEach(function (b) {
        left = Math.min(left, b[0]); top = Math.min(top, b[1]);
        right = Math.max(right, b[0] + b[2]); bottom = Math.max(bottom, b[1] + b[3]);
      });
      left = Math.floor(left); top = Math.floor(top);
      var w = Math.max(1, Math.ceil(right) - left), h = Math.max(1, Math.ceil(bottom) - top);
      var mask = canvas(w, h), m = mask.getContext('2d');
      bands.forEach(function (b) {
        var a = coverage(b[4], original);
        // Explicit background bands erase earlier pixels. Blend colors retain their measured coverage.
        m.clearRect(b[0] - left, b[1] - top, b[2], b[3]);
        if (a > 0) { m.fillStyle = 'rgba(255,255,255,' + a + ')'; m.fillRect(b[0] - left, b[1] - top, b[2], b[3]); }
      });
      var image = canvas(w, h), p = image.getContext('2d');
      if (type === 'stone') {
        fillStone(p); p.fillRect(0, 0, w, h);
        p.globalCompositeOperation = 'destination-in'; p.drawImage(mask, 0, 0);
        var edge = canvas(w, h), e = edge.getContext('2d');
        e.drawImage(mask, 0, 0);
        e.globalCompositeOperation = 'destination-out'; e.drawImage(mask, 0, h < 12 ? 2 : 6);
        e.globalCompositeOperation = 'source-in'; e.fillStyle = C.edge; e.fillRect(0, 0, w, h);
        p.globalCompositeOperation = 'source-over'; p.drawImage(edge, 0, 0);
      } else {
        p.fillStyle = type === 'danger' ? C.danger : C.gold; p.fillRect(0, 0, w, h);
        p.globalCompositeOperation = 'destination-in'; p.drawImage(mask, 0, 0);
      }
      asset = entries[key] = { image: image, x: left, y: top };
    }
    ctx.drawImage(asset.image, x + asset.x, y + asset.y);
  }
  function door(ctx, d, time, won) {
    if (d.hidden || d.alpha !== undefined && d.alpha <= 0.015) return;
    ctx.save();
    ctx.globalAlpha *= d.alpha === undefined ? 1 : d.alpha;
    var x = d.x, y = d.y, w = d.w, h = d.h, trim = Math.min(4, w / 6);
    ctx.beginPath(); ctx.rect(x, y, w, h); ctx.clip();
    ctx.fillStyle = '#70533c'; ctx.fillRect(x, y, w, h);
    ctx.fillStyle = '#e8ba70'; ctx.fillRect(x + 1, y + 1, w - 2, h - 2);
    var g = ctx.createLinearGradient(x, y, x + w, y + h);
    g.addColorStop(0, '#acc1e2'); g.addColorStop(0.5, '#728eb6'); g.addColorStop(1, '#e5d4b4');
    ctx.fillStyle = g; ctx.fillRect(x + trim, y + trim, w - trim * 2, h - trim);
    ctx.fillStyle = '#fff0d3'; ctx.fillRect(x + trim, y, w - trim * 2, 2);
    ctx.fillStyle = '#916c43'; ctx.fillRect(x, y + h - 2, w, 2);
    for (var side of [0, 1]) {
      var sx = x + (side ? w - trim : 0);
      ctx.fillStyle = '#f8df9c'; ctx.fillRect(sx + 1, y + 7, 1, h - 12);
      circle(ctx, sx + trim / 2, y + h - 6, 0.8, '#835d3e');
    }
    var phase = reduced ? 0 : time * 0.6;
    ctx.globalAlpha *= 0.4;
    for (var i = 0; i < 5; i++) {
      var fy = ((i * 0.21 + phase * 0.12) % 1) * (h - 8);
      circle(ctx, x + w * (0.3 + (i % 3) * 0.17), y + h - 4 - fy, 0.8, C.cream);
    }
    if (won) { ctx.fillStyle = '#fff1cbaa'; ctx.fillRect(x + trim, y + trim, w - trim * 2, h - trim); }
    ctx.restore();
  }
  root.OODClockwork = {
    background: drawBackground, colors: C, platform: platform, pixels: pixels,
    door: door, fillStone: fillStone, gear: gear, decorations: decorations, hudColor: hudColor,
    sceneryColor: sceneryColor
  };
})(typeof globalThis !== 'undefined' ? globalThis : this);
