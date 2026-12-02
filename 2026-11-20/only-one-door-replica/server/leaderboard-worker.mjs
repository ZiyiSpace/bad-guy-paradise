const DEFAULT_VERSION = 'desktop-r122-score-v1';
const DEFAULT_ORIGINS = 'https://door.ziyi.pp.ua,https://only-one-door-ziyi.pages.dev';
const MAX_BYTES = 256 * 1024;
const MAX_TIME = 7 * 24 * 60 * 60 * 1000;
const TOKEN = /^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}$/;
const FORBIDDEN = new Set(['__proto__', 'constructor', 'prototype']);
const LEVEL_IDS = new Set([
  '1-1-1', '1-1-2', '1-1-3', '1-1-4', '1-1-5',
  '1-2-1', '1-2-2', '1-2-3', '1-2-4', '1-2-5',
  '1-3-1', '1-3-2', '1-3-3', '1-3-4', '1-3-5',
  '1-4-1', '1-4-2', '1-4-3', '1-4-4', '1-4-5',
  '1-5-1', '1-5-2', '1-5-3', '1-5-4', '1-5-5',
  '1-6-1', '1-6-2', '1-6-3', '1-6-4', '1-6-5',
  '1-7-1', '1-7-2', '1-7-3', '1-7-4', '1-7-5',
  '1-8-1', '1-8-2', '1-8-3', '1-8-4', '1-8-5',
  '1-9-1', '1-9-2', '1-9-3', '1-9-4', '1-9-5',
  '1-10-1', '1-10-2', '1-10-3', '1-10-4', '1-10-5',
  '1-11-1', '1-11-2', '1-11-3', '1-11-4', '1-11-5',
  '1-12-1', '1-12-2', '1-12-3', '1-12-4', '1-12-5',
  '1-13-1', '1-13-2', '1-13-3', '1-13-4', '1-13-5',
  '1-14-1', '1-14-2', '1-14-3', '1-14-4', '1-14-5',
  '1-15-1', '1-15-2', '1-15-3', '1-15-4', '1-15-5',
  '1-16-1', '1-16-2', '1-16-3', '1-16-4', '1-16-5',
  '2-1-1', '2-1-2', '2-1-3', '2-1-4', '2-1-5',
  '2-2-1', '2-2-2', '2-2-3', '2-2-4', '2-2-5',
  '2-3-1', '2-3-2', '2-3-3', '2-3-4', '2-3-5',
  '2-4-1', '2-4-2', '2-4-3', '2-4-4', '2-4-5',
  '2-5-1', '2-5-2', '2-5-3', '2-5-4', '2-5-5',
  '2-6-1', '2-6-2', '2-6-3', '2-6-4', '2-6-5',
  '2-7-1', '2-7-2', '2-7-3', '2-7-4', '2-7-5',
  '2-8-1', '2-8-2', '2-8-3', '2-8-4', '2-8-5',
  '2-9-1', '2-9-2', '2-9-3', '2-9-4', '2-9-5',
  '2-10-1', '2-10-2', '2-10-3', '2-10-4', '2-10-5',
  '2-11-1', '2-11-2', '2-11-3', '2-11-4', '2-11-5',
  '2-12-1', '2-12-2', '2-12-3', '2-12-4', '2-12-5',
  '2-13-1', '2-13-2', '2-13-3', '2-13-4', '2-13-5',
  '2-14-final',
  '3-1-1', '3-1-2', '3-1-3', '3-1-4', '3-1-5',
  '3-2-1', '3-2-2', '3-2-3', '3-2-4', '3-2-5',
  '3-3-1', '3-3-2', '3-3-3', '3-3-4', '3-3-5',
  '3-4-1', '3-4-2', '3-4-3', '3-4-4', '3-4-5',
  '3-5-1', '3-5-2', '3-5-3', '3-5-4', '3-5-5',
  '3-6-1', '3-6-2', '3-6-3', '3-6-4', '3-6-5',
  '3-7-1', '3-7-2', '3-7-3', '3-7-4', '3-7-5',
  '3-8-final',
  '3-9-1', '3-9-2', '3-9-3', '3-9-4', '3-9-5',
  '3-10-1', '3-10-2', '3-10-3', '3-10-4', '3-10-5',
  '3-11-1', '3-11-2', '3-11-3', '3-11-4', '3-11-5',
  '3-12-1', '3-12-2', '3-12-3', '3-12-4', '3-12-5',
  '3-13-1', '3-13-2', '3-13-3', '3-13-4', '3-13-5',
  '3-14-1', '3-14-2', '3-14-3', '3-14-4', '3-14-5',
  '3-15-1', '3-15-2', '3-15-3', '3-15-4', '3-15-5',
  '3-16-1', '3-16-2', '3-16-3', '3-16-4', '3-16-5'
]);

class ApiError extends Error {
  constructor(status, message) {
    super(message);
    this.status = status;
  }
}

function invalid(message) { throw new ApiError(400, message); }
function token(value) {
  if (typeof value !== 'string' || !TOKEN.test(value) || FORBIDDEN.has(value)) {
    invalid('\u6807\u8bc6\u683c\u5f0f\u65e0\u6548');
  }
  return value;
}
function fields(value, expected) {
  if (!value || typeof value !== 'object' || Array.isArray(value) ||
      Object.keys(value).length !== expected.length ||
      expected.some(key => !Object.prototype.hasOwnProperty.call(value, key))) {
    invalid('\u6570\u636e\u683c\u5f0f\u65e0\u6548\u6216\u542b\u4e0d\u652f\u6301\u7684\u5b57\u6bb5');
  }
}
function integer(value, min, max) {
  if (!Number.isSafeInteger(value) || value < min || value > max) {
    invalid('\u6210\u7ee9\u6570\u503c\u5fc5\u987b\u662f\u8303\u56f4\u5185\u7684\u6709\u6548\u6574\u6570');
  }
  return value;
}
function nickname(value) {
  if (typeof value !== 'string') invalid('\u6635\u79f0\u5fc5\u987b\u662f\u6587\u5b57');
  const name = value.trim();
  if (!name || name.length > 24 || !name.replace(/[\u200b-\u200f\u2060\ufeff]/g, '') ||
      /[\u0000-\u001f\u007f-\u009f\u202a-\u202e\u2066-\u2069<>]/.test(name)) {
    invalid('\u6635\u79f0\u9700\u4e3a1\u81f324\u4e2a\u53ef\u89c1\u5b57\u7b26\uff0c\u4e0d\u80fd\u542b\u63a7\u5236\u5b57\u7b26\u6216\u5c16\u62ec\u53f7');
  }
  return name;
}
function run(value) {
  fields(value, ['runId', 'deaths', 'timeMs', 'finishedAt']);
  return {
    runId: token(value.runId),
    deaths: integer(value.deaths, 0, 1000000),
    timeMs: integer(value.timeMs, 1, MAX_TIME),
    finishedAt: integer(value.finishedAt, 0, Number.MAX_SAFE_INTEGER)
  };
}
function compare(a, b, kind) {
  return kind === 'deaths'
    ? a.deaths - b.deaths || a.timeMs - b.timeMs
    : a.timeMs - b.timeMs || a.deaths - b.deaths;
}
function validateSync(body, version) {
  fields(body, ['id', 'nickname', 'secret', 'scoreVersion', 'records']);
  const id = token(body.id);
  const name = nickname(body.nickname);
  if (typeof body.secret !== 'string' || !/^[0-9a-f]{64}$/.test(body.secret)) {
    invalid('\u73a9\u5bb6\u79c1\u5bc6\u51ed\u636e\u683c\u5f0f\u65e0\u6548');
  }
  if (body.scoreVersion !== version) invalid('\u6210\u7ee9\u7248\u672c\u4e0d\u5339\u914d');
  if (!Array.isArray(body.records) || body.records.length > LEVEL_IDS.size) {
    invalid('\u6210\u7ee9\u5217\u8868\u65e0\u6548\u6216\u8d85\u8fc7222\u9879');
  }
  const levels = new Set();
  const runs = new Map();
  for (const record of body.records) {
    fields(record, ['levelId', 'deaths', 'time']);
    if (!LEVEL_IDS.has(record.levelId) || levels.has(record.levelId)) {
      invalid('\u5173\u5361\u4e0d\u5b58\u5728\u6216\u6210\u7ee9\u5173\u5361\u91cd\u590d');
    }
    levels.add(record.levelId);
    const a = record.deaths === null ? null : run(record.deaths);
    const b = record.time === null ? null : run(record.time);
    if (a && b && (compare(a, b, 'deaths') > 0 || compare(b, a, 'time') > 0)) {
      invalid('\u4e24\u9879\u6700\u4f73\u6210\u7ee9\u4e0d\u4e00\u81f4');
    }
    for (const candidate of [a, b]) {
      if (!candidate) continue;
      const value = { levelId: record.levelId, ...candidate };
      const existing = runs.get(candidate.runId);
      if (existing && JSON.stringify(existing) !== JSON.stringify(value)) {
        invalid('\u540c\u4e00\u6311\u6218ID\u7684\u6210\u7ee9\u51b2\u7a81');
      }
      runs.set(candidate.runId, value);
    }
  }
  // Stable ordering only selects a run within a new exact tie; persisted ties never change.
  const candidates = [...runs.values()].sort((a, b) =>
    a.runId < b.runId ? -1 : a.runId > b.runId ? 1 : 0);
  return { id, nickname: name, secret: body.secret, candidates, accepted: levels.size };
}

async function readJson(request) {
  if ((request.headers.get('content-type') || '').split(';')[0].trim().toLowerCase() !==
      'application/json') {
    throw new ApiError(415, '\u8bf7\u4f7f\u7528application/json');
  }
  const length = request.headers.get('content-length');
  if (length && /^\d+$/.test(length) && Number(length) > MAX_BYTES) {
    throw new ApiError(413, '\u8bf7\u6c42\u4e0d\u80fd\u8d85\u8fc7256KB');
  }
  const reader = request.body?.getReader();
  if (!reader) invalid('\u8bf7\u6c42\u4e0d\u662f\u6709\u6548\u7684JSON');
  const chunks = [];
  let size = 0;
  try {
    while (true) {
      const { value, done } = await reader.read();
      if (done) break;
      size += value.byteLength;
      if (size > MAX_BYTES) {
        // Cancellation must not block the error response on a streaming client.
        void reader.cancel().catch(() => {});
        throw new ApiError(413, '\u8bf7\u6c42\u4e0d\u80fd\u8d85\u8fc7256KB');
      }
      chunks.push(value);
    }
  } catch (error) {
    if (error instanceof ApiError) throw error;
    invalid('\u8bf7\u6c42\u6b63\u6587\u8bfb\u53d6\u5931\u8d25');
  } finally {
    reader.releaseLock();
  }
  const bytes = new Uint8Array(size);
  let offset = 0;
  for (const chunk of chunks) {
    bytes.set(chunk, offset);
    offset += chunk.byteLength;
  }
  try { return JSON.parse(new TextDecoder('utf-8', { fatal: true }).decode(bytes)); }
  catch { invalid('\u8bf7\u6c42\u4e0d\u662f\u6709\u6548\u7684JSON'); }
}

function database(env) {
  if (!env.SCORES || typeof env.SCORES.prepare !== 'function' ||
      typeof env.SCORES.batch !== 'function') {
    throw new ApiError(503, '\u516c\u5171\u6210\u7ee9\u670d\u52a1\u6682\u4e0d\u53ef\u7528');
  }
  return typeof env.SCORES.withSession === 'function'
    ? env.SCORES.withSession('first-primary') : env.SCORES;
}
async function secretHash(secret) {
  const digest = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(secret));
  return [...new Uint8Array(digest)].map(n => n.toString(16).padStart(2, '0')).join('');
}

function upsertSql(kind) {
  const primary = kind === 'deaths' ? 'deaths' : 'time_ms';
  const secondary = kind === 'deaths' ? 'time_ms' : 'deaths';
  // JSON expansion keeps a full 222-level sync well below D1 query/bind limits.
  // Every candidate passes the INSERT trigger, including non-improving replays.
  return `INSERT INTO score_bests
    (player_id, level_id, version, kind, run_id, deaths, time_ms, finished_at)
    SELECT ?, json_extract(value, '$.levelId'), ?, '${kind}',
      json_extract(value, '$.runId'), json_extract(value, '$.deaths'),
      json_extract(value, '$.timeMs'), json_extract(value, '$.finishedAt')
    FROM json_each(?)
    WHERE EXISTS (SELECT 1 FROM score_players WHERE id = ? AND secret_hash = ?)
    ORDER BY json_extract(value, '$.runId') COLLATE BINARY
    ON CONFLICT(player_id, level_id, version, kind) DO UPDATE SET
      run_id = excluded.run_id, deaths = excluded.deaths,
      time_ms = excluded.time_ms, finished_at = excluded.finished_at
    WHERE excluded.${primary} < score_bests.${primary}
      OR (excluded.${primary} = score_bests.${primary}
          AND excluded.${secondary} < score_bests.${secondary})`;
}

async function sync(db, value, version) {
  const hash = await secretHash(value.secret);
  const existing = await db.prepare('SELECT secret_hash FROM score_players WHERE id = ?')
    .bind(value.id).first();
  if (existing && existing.secret_hash !== hash) {
    throw new ApiError(403, '\u73a9\u5bb6\u79c1\u5bc6\u51ed\u636e\u4e0d\u5339\u914d');
  }
  const candidates = JSON.stringify(value.candidates);
  // Conditional writes also protect a first-claim race after the preflight read.
  const results = await db.batch([
    db.prepare(`INSERT INTO score_players (id, nickname, secret_hash)
      VALUES (?, ?, ?) ON CONFLICT(id) DO NOTHING`).bind(value.id, value.nickname, hash),
    db.prepare(`INSERT INTO score_sync_guard (player_id, version, candidates)
      SELECT ?, ?, ? WHERE EXISTS
        (SELECT 1 FROM score_players WHERE id = ? AND secret_hash = ?)`)
      .bind(value.id, version, candidates, value.id, hash),
    db.prepare('UPDATE score_players SET nickname = ? WHERE id = ? AND secret_hash = ?')
      .bind(value.nickname, value.id, hash),
    ...['deaths', 'time'].map(kind => db.prepare(upsertSql(kind))
      .bind(value.id, version, candidates, value.id, hash)),
    db.prepare('SELECT secret_hash FROM score_players WHERE id = ?').bind(value.id)
  ]);
  if (results[results.length - 1]?.results?.[0]?.secret_hash !== hash) {
    throw new ApiError(409, '\u73a9\u5bb6ID\u5df2\u88ab\u5360\u7528\uff0c\u8bf7\u4fdd\u7559\u539f\u51ed\u636e\u6216\u4f7f\u7528\u65b0ID');
  }
  return { ok: true, stored: true, accepted: value.accepted };
}

function leaderboardParams(url, version) {
  const allowed = new Set(['level', 'kind', 'version', 'me', 'limit']);
  for (const key of url.searchParams.keys()) {
    if (!allowed.has(key) || url.searchParams.getAll(key).length !== 1) {
      invalid('\u67e5\u8be2\u53c2\u6570\u65e0\u6548\u6216\u91cd\u590d');
    }
  }
  const level = url.searchParams.get('level');
  const kind = url.searchParams.get('kind');
  if (!LEVEL_IDS.has(level)) invalid('\u5173\u5361\u4e0d\u5b58\u5728');
  if (kind !== 'deaths' && kind !== 'time') invalid('\u6392\u884c\u699c\u7c7b\u578b\u65e0\u6548');
  if (url.searchParams.has('version') && url.searchParams.get('version') !== version) {
    invalid('\u6210\u7ee9\u7248\u672c\u4e0d\u5339\u914d');
  }
  const me = url.searchParams.has('me') ? token(url.searchParams.get('me')) : null;
  const rawLimit = url.searchParams.get('limit') ?? '50';
  if (!/^[1-9]\d{0,2}$/.test(rawLimit) || Number(rawLimit) > 100) {
    invalid('\u6392\u884c\u699c\u6570\u91cf\u9700\u4e3a1\u81f3100');
  }
  return { level, kind, me, limit: Number(rawLimit) };
}
async function leaderboard(db, params, version) {
  const order = params.kind === 'deaths' ? 'deaths, time_ms' : 'time_ms, deaths';
  const result = await db.prepare(`WITH ranked AS (
    SELECT player_id, run_id, deaths, time_ms, finished_at,
      RANK() OVER (ORDER BY ${order}) AS rank,
      ROW_NUMBER() OVER (ORDER BY ${order}, player_id COLLATE BINARY) AS position,
      COUNT(*) OVER () AS total
    FROM score_bests WHERE level_id = ? AND version = ? AND kind = ?
  )
  SELECT ranked.*, score_players.nickname FROM ranked
    JOIN score_players ON score_players.id = ranked.player_id
    WHERE position <= ? OR player_id = ? ORDER BY position`)
    .bind(params.level, version, params.kind, params.limit, params.me).all();
  const publicRow = row => ({
    rank: row.rank, id: row.player_id, nickname: row.nickname,
    deaths: row.deaths, timeMs: row.time_ms, runId: row.run_id,
    finishedAt: row.finished_at, isMe: row.player_id === params.me
  });
  const records = result.results || [];
  return {
    ok: true,
    rows: records.filter(row => row.position <= params.limit).map(publicRow),
    mine: records.find(row => row.player_id === params.me)
      ? publicRow(records.find(row => row.player_id === params.me)) : null,
    total: records[0]?.total ?? 0,
    version
  };
}

export default {
  async fetch(request, env = {}) {
    const origin = request.headers.get('origin');
    const origins = new Set(String(env.ALLOWED_ORIGINS ?? DEFAULT_ORIGINS)
      .split(',').map(value => value.trim()).filter(Boolean));
    const allowedOrigin = origin !== null && origin !== 'null' && origins.has(origin);
    const headers = new Headers({
      'content-type': 'application/json; charset=utf-8',
      'cache-control': 'no-store',
      'x-content-type-options': 'nosniff',
      vary: 'Origin'
    });
    if (allowedOrigin) headers.set('access-control-allow-origin', origin);
    const json = (body, status = 200) =>
      new Response(JSON.stringify(body), { status, headers });
    try {
      const url = new URL(request.url);
      const methods = {
        '/api/ood/health': 'GET',
        '/api/ood/sync': 'POST',
        '/api/ood/leaderboard': 'GET'
      };
      const method = methods[url.pathname];
      if (!method) throw new ApiError(404, '\u63a5\u53e3\u4e0d\u5b58\u5728');
      if (request.method === 'OPTIONS') {
        if (!allowedOrigin) throw new ApiError(403, '\u4e0d\u5141\u8bb8\u6b64\u6765\u6e90');
        const requestedMethod = request.headers.get('access-control-request-method');
        const requestedHeaders = request.headers.get('access-control-request-headers');
        if ((requestedMethod && requestedMethod !== method) ||
            (requestedHeaders && requestedHeaders.split(',')
              .some(name => name.trim().toLowerCase() !== 'content-type'))) {
          throw new ApiError(403, '\u4e0d\u5141\u8bb8\u6b64\u8de8\u57df\u8bf7\u6c42');
        }
        headers.set('access-control-allow-methods', `${method}, OPTIONS`);
        headers.set('access-control-allow-headers', 'Content-Type');
        headers.set('vary', 'Origin, Access-Control-Request-Method, Access-Control-Request-Headers');
        return new Response(null, { status: 204, headers });
      }
      if (request.method !== method) {
        headers.set('allow', `${method}, OPTIONS`);
        throw new ApiError(405, '\u8bf7\u6c42\u65b9\u6cd5\u4e0d\u5141\u8bb8');
      }
      if (method === 'POST' && !allowedOrigin) {
        throw new ApiError(403, '\u4e0d\u5141\u8bb8\u6b64\u6765\u6e90');
      }
      const version = env.SCORE_VERSION ?? DEFAULT_VERSION;
      if (typeof version !== 'string' || !TOKEN.test(version) || FORBIDDEN.has(version)) {
        throw new ApiError(503, '\u516c\u5171\u6210\u7ee9\u670d\u52a1\u914d\u7f6e\u65e0\u6548');
      }
      if (url.pathname === '/api/ood/sync') {
        if (url.search) invalid('\u540c\u6b65\u63a5\u53e3\u4e0d\u652f\u6301\u67e5\u8be2\u53c2\u6570');
        const value = validateSync(await readJson(request), version);
        return json(await sync(database(env), value, version));
      }
      if (url.pathname === '/api/ood/leaderboard') {
        const params = leaderboardParams(url, version);
        return json(await leaderboard(database(env), params, version));
      }
      if (url.search) invalid('\u5065\u5eb7\u63a5\u53e3\u4e0d\u652f\u6301\u67e5\u8be2\u53c2\u6570');
      await database(env).prepare('SELECT 1 AS ok').first();
      return json({ ok: true, version });
    } catch (error) {
      if (error instanceof ApiError) return json({ ok: false, error: error.message }, error.status);
      if (String(error?.message).includes('OOD_RUN_CONFLICT')) {
        return json({
          ok: false, error: '\u540c\u4e00\u6311\u6218ID\u7684\u5df2\u4fdd\u5b58\u6210\u7ee9\u51b2\u7a81'
        }, 409);
      }
      return json({
        ok: false, error: '\u516c\u5171\u6210\u7ee9\u670d\u52a1\u6682\u4e0d\u53ef\u7528\uff0c\u8bf7\u7a0d\u540e\u91cd\u8bd5'
      }, 503);
    }
  }
};
