PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS score_levels (
  id TEXT PRIMARY KEY NOT NULL
);

INSERT OR IGNORE INTO score_levels (id) VALUES
  ('1-1-1'), ('1-1-2'), ('1-1-3'), ('1-1-4'), ('1-1-5'),
  ('1-2-1'), ('1-2-2'), ('1-2-3'), ('1-2-4'), ('1-2-5'),
  ('1-3-1'), ('1-3-2'), ('1-3-3'), ('1-3-4'), ('1-3-5'),
  ('1-4-1'), ('1-4-2'), ('1-4-3'), ('1-4-4'), ('1-4-5'),
  ('1-5-1'), ('1-5-2'), ('1-5-3'), ('1-5-4'), ('1-5-5'),
  ('1-6-1'), ('1-6-2'), ('1-6-3'), ('1-6-4'), ('1-6-5'),
  ('1-7-1'), ('1-7-2'), ('1-7-3'), ('1-7-4'), ('1-7-5'),
  ('1-8-1'), ('1-8-2'), ('1-8-3'), ('1-8-4'), ('1-8-5'),
  ('1-9-1'), ('1-9-2'), ('1-9-3'), ('1-9-4'), ('1-9-5'),
  ('1-10-1'), ('1-10-2'), ('1-10-3'), ('1-10-4'), ('1-10-5'),
  ('1-11-1'), ('1-11-2'), ('1-11-3'), ('1-11-4'), ('1-11-5'),
  ('1-12-1'), ('1-12-2'), ('1-12-3'), ('1-12-4'), ('1-12-5'),
  ('1-13-1'), ('1-13-2'), ('1-13-3'), ('1-13-4'), ('1-13-5'),
  ('1-14-1'), ('1-14-2'), ('1-14-3'), ('1-14-4'), ('1-14-5'),
  ('1-15-1'), ('1-15-2'), ('1-15-3'), ('1-15-4'), ('1-15-5'),
  ('1-16-1'), ('1-16-2'), ('1-16-3'), ('1-16-4'), ('1-16-5'),
  ('2-1-1'), ('2-1-2'), ('2-1-3'), ('2-1-4'), ('2-1-5'),
  ('2-2-1'), ('2-2-2'), ('2-2-3'), ('2-2-4'), ('2-2-5'),
  ('2-3-1'), ('2-3-2'), ('2-3-3'), ('2-3-4'), ('2-3-5'),
  ('2-4-1'), ('2-4-2'), ('2-4-3'), ('2-4-4'), ('2-4-5'),
  ('2-5-1'), ('2-5-2'), ('2-5-3'), ('2-5-4'), ('2-5-5'),
  ('2-6-1'), ('2-6-2'), ('2-6-3'), ('2-6-4'), ('2-6-5'),
  ('2-7-1'), ('2-7-2'), ('2-7-3'), ('2-7-4'), ('2-7-5'),
  ('2-8-1'), ('2-8-2'), ('2-8-3'), ('2-8-4'), ('2-8-5'),
  ('2-9-1'), ('2-9-2'), ('2-9-3'), ('2-9-4'), ('2-9-5'),
  ('2-10-1'), ('2-10-2'), ('2-10-3'), ('2-10-4'), ('2-10-5'),
  ('2-11-1'), ('2-11-2'), ('2-11-3'), ('2-11-4'), ('2-11-5'),
  ('2-12-1'), ('2-12-2'), ('2-12-3'), ('2-12-4'), ('2-12-5'),
  ('2-13-1'), ('2-13-2'), ('2-13-3'), ('2-13-4'), ('2-13-5'),
  ('2-14-final'),
  ('3-1-1'), ('3-1-2'), ('3-1-3'), ('3-1-4'), ('3-1-5'),
  ('3-2-1'), ('3-2-2'), ('3-2-3'), ('3-2-4'), ('3-2-5'),
  ('3-3-1'), ('3-3-2'), ('3-3-3'), ('3-3-4'), ('3-3-5'),
  ('3-4-1'), ('3-4-2'), ('3-4-3'), ('3-4-4'), ('3-4-5'),
  ('3-5-1'), ('3-5-2'), ('3-5-3'), ('3-5-4'), ('3-5-5'),
  ('3-6-1'), ('3-6-2'), ('3-6-3'), ('3-6-4'), ('3-6-5'),
  ('3-7-1'), ('3-7-2'), ('3-7-3'), ('3-7-4'), ('3-7-5'),
  ('3-8-final'),
  ('3-9-1'), ('3-9-2'), ('3-9-3'), ('3-9-4'), ('3-9-5'),
  ('3-10-1'), ('3-10-2'), ('3-10-3'), ('3-10-4'), ('3-10-5'),
  ('3-11-1'), ('3-11-2'), ('3-11-3'), ('3-11-4'), ('3-11-5'),
  ('3-12-1'), ('3-12-2'), ('3-12-3'), ('3-12-4'), ('3-12-5'),
  ('3-13-1'), ('3-13-2'), ('3-13-3'), ('3-13-4'), ('3-13-5'),
  ('3-14-1'), ('3-14-2'), ('3-14-3'), ('3-14-4'), ('3-14-5'),
  ('3-15-1'), ('3-15-2'), ('3-15-3'), ('3-15-4'), ('3-15-5'),
  ('3-16-1'), ('3-16-2'), ('3-16-3'), ('3-16-4'), ('3-16-5');

CREATE TABLE IF NOT EXISTS score_players (
  id TEXT PRIMARY KEY NOT NULL CHECK (
    length(id) BETWEEN 1 AND 128 AND id GLOB '[A-Za-z0-9]*'
    AND id NOT GLOB '*[^A-Za-z0-9._:-]*'
    AND id NOT IN ('__proto__', 'constructor', 'prototype')
  ),
  nickname TEXT NOT NULL CHECK (length(nickname) BETWEEN 1 AND 24),
  secret_hash TEXT NOT NULL CHECK (
    length(secret_hash) = 64 AND secret_hash NOT GLOB '*[^0-9a-f]*'
  )
);

CREATE TABLE IF NOT EXISTS score_bests (
  player_id TEXT NOT NULL REFERENCES score_players(id),
  level_id TEXT NOT NULL REFERENCES score_levels(id),
  version TEXT NOT NULL CHECK (
    length(version) BETWEEN 1 AND 128 AND version GLOB '[A-Za-z0-9]*'
    AND version NOT GLOB '*[^A-Za-z0-9._:-]*'
    AND version NOT IN ('__proto__', 'constructor', 'prototype')
  ),
  kind TEXT NOT NULL CHECK (kind IN ('deaths', 'time')),
  run_id TEXT NOT NULL CHECK (
    length(run_id) BETWEEN 1 AND 128 AND run_id GLOB '[A-Za-z0-9]*'
    AND run_id NOT GLOB '*[^A-Za-z0-9._:-]*'
    AND run_id NOT IN ('__proto__', 'constructor', 'prototype')
  ),
  deaths INTEGER NOT NULL CHECK (typeof(deaths) = 'integer' AND deaths BETWEEN 0 AND 1000000),
  time_ms INTEGER NOT NULL CHECK (typeof(time_ms) = 'integer' AND time_ms BETWEEN 1 AND 604800000),
  finished_at INTEGER NOT NULL CHECK (
    typeof(finished_at) = 'integer' AND finished_at BETWEEN 0 AND 9007199254740991
  ),
  PRIMARY KEY (player_id, level_id, version, kind)
);

CREATE INDEX IF NOT EXISTS score_deaths_order
  ON score_bests(level_id, version, kind, deaths, time_ms, player_id);
CREATE INDEX IF NOT EXISTS score_time_order
  ON score_bests(level_id, version, kind, time_ms, deaths, player_id);
CREATE INDEX IF NOT EXISTS score_retained_runs
  ON score_bests(player_id, version, run_id);

-- This empty view validates the entire snapshot inside the batch, before bests
-- are replaced. It stores no candidates and prevents ordering-dependent conflicts.
CREATE VIEW IF NOT EXISTS score_sync_guard AS
  SELECT NULL AS player_id, NULL AS version, NULL AS candidates WHERE 0;

CREATE TRIGGER IF NOT EXISTS score_sync_guard_insert
INSTEAD OF INSERT ON score_sync_guard
WHEN EXISTS (
  SELECT 1 FROM json_each(NEW.candidates) AS candidate
    JOIN score_bests AS best ON best.player_id = NEW.player_id
      AND best.version = NEW.version
      AND best.run_id = json_extract(candidate.value, '$.runId')
    WHERE best.level_id != json_extract(candidate.value, '$.levelId')
      OR best.deaths != json_extract(candidate.value, '$.deaths')
      OR best.time_ms != json_extract(candidate.value, '$.timeMs')
      OR best.finished_at != json_extract(candidate.value, '$.finishedAt')
)
BEGIN
  SELECT RAISE(ABORT, 'OOD_RUN_CONFLICT');
END;

-- A retained run ID denotes a complete immutable run, even on a non-improving replay.
-- Superseded runs are not kept as an unbounded submission history.
CREATE TRIGGER IF NOT EXISTS score_run_insert_guard
BEFORE INSERT ON score_bests
WHEN EXISTS (
  SELECT 1 FROM score_bests WHERE player_id = NEW.player_id
    AND version = NEW.version AND run_id = NEW.run_id
    AND (level_id != NEW.level_id OR deaths != NEW.deaths
      OR time_ms != NEW.time_ms OR finished_at != NEW.finished_at)
)
BEGIN
  SELECT RAISE(ABORT, 'OOD_RUN_CONFLICT');
END;

CREATE TRIGGER IF NOT EXISTS score_run_update_guard
BEFORE UPDATE ON score_bests
WHEN EXISTS (
  SELECT 1 FROM score_bests WHERE player_id = NEW.player_id
    AND version = NEW.version AND run_id = NEW.run_id
    AND (level_id != NEW.level_id OR deaths != NEW.deaths
      OR time_ms != NEW.time_ms OR finished_at != NEW.finished_at)
)
BEGIN
  SELECT RAISE(ABORT, 'OOD_RUN_CONFLICT');
END;
