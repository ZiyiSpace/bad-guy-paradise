/* Completed best scores only; progress and the private identity stay in the browser. */
(function (root, factory) {
  'use strict';
  if (typeof module === 'object' && module.exports) module.exports = factory();
  else root.OODSharedBoard = factory();
}(typeof globalThis !== 'undefined' ? globalThis : this, function () {
  'use strict';
  function createClient(options) {
    var store = options.store;
    var fetcher = options.fetch;
    var endpoint = options.endpoint || 'https://door.ziyi.pp.ua/api/ood';
    var version = options.scoreVersion || 'desktop-r122-score-v1';
    var levelIds = options.levelIds.slice();
    var notify = options.onChange || function () {};
    var locks = options.locks;
    var last = {};
    var flight = null;
    var queued = false;
    var current = { state: 'idle', message: '通关成绩自动同步到公网；进度保存在本机。', id: '' };

    function status(state, message, id) {
      current = { state: state, message: message, id: id || store.active().id };
      notify(Object.assign({}, current));
    }
    async function request(path, init) {
      var controller = typeof AbortController !== 'undefined' ? new AbortController() : null;
      var timer = controller && setTimeout(function () { controller.abort(); }, 10000);
      try {
        var response = await fetcher(endpoint + path, Object.assign({ cache: 'no-store', signal: controller && controller.signal }, init));
        var data = await response.json();
        if (!response.ok || !data || data.ok !== true) {
          var error = new Error(data && (data.error || data.message) || '排行榜暂时不可用');
          error.status = response.status;
          throw error;
        }
        return data;
      } finally { if (timer) clearTimeout(timer); }
    }
    async function snapshot() {
      var make = function () {
        var identity = store.publicIdentity();
        var records = [];
        levelIds.forEach(function (id) {
          var best = store.best(id);
          if (best.deaths || best.time) records.push({ levelId: id, deaths: best.deaths, time: best.time });
        });
        return { id: identity.id, nickname: identity.nickname, secret: identity.secret, scoreVersion: version, records: records };
      };
      return locks && typeof locks.request === 'function' ?
        locks.request('ood-public-identity', make) : make();
    }
    function sync(force) {
      if (flight) {
        queued = true;
        return flight;
      }
      flight = (async function () {
        var body;
        try {
          body = await snapshot();
          if (!store.status().persistent) throw new Error('请先导出本机存档；身份未能保存，成绩暂未上传');
          var text = JSON.stringify(body);
          if (!force && last[body.id] === text) return { ok: true, cached: true };
          status('syncing', '正在同步当前玩家的通关成绩…', body.id);
          var result = await request('/sync', { method: 'POST', headers: { 'content-type': 'application/json' }, body: text });
          last[body.id] = text;
          if (store.active().id === body.id) status('synced', '当前玩家的已有完整成绩已同步到公网。', body.id);
          return result;
        } catch (error) {
          if (!body || store.active().id === body.id) {
            status('failed', (error.status === 403 || error.status === 409) ?
              '排行榜身份不匹配，请导入原来的存档备份。' :
              '成绩尚未同步：' + error.message + '。本机进度和成绩仍保留，可重试。');
          }
          return { ok: false };
        } finally {
          flight = null;
          if (queued) {
            queued = false;
            // A win, rename or profile switch during the request needs a fresh snapshot.
            Promise.resolve().then(function () { sync(false); });
          }
        }
      }());
      return flight;
    }
    return {
      sync: sync,
      status: function () { return Object.assign({}, current); },
      leaderboard: function (levelId, kind, id) {
        if (levelIds.indexOf(levelId) < 0 || ['deaths', 'time'].indexOf(kind) < 0) return Promise.reject(new Error('榜单参数无效'));
        return request('/leaderboard?level=' + encodeURIComponent(levelId) + '&kind=' + kind +
          '&version=' + encodeURIComponent(version) + '&me=' + encodeURIComponent(id || store.active().id) + '&limit=50');
      }
    };
  }
  return { createClient: createClient };
}));
