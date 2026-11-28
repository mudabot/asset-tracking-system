CREATE TABLE IF NOT EXISTS observations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ts REAL NOT NULL,
    cam TEXT NOT NULL,
    track_id INTEGER,
    class TEXT NOT NULL,
    x_px REAL, y_px REAL,
    x_m REAL, y_m REAL
);
CREATE TABLE IF NOT EXISTS assets (
    asset_id INTEGER PRIMARY KEY AUTOINCREMENT,
    class TEXT NOT NULL,
    label TEXT,
    last_x_m REAL, last_y_m REAL,
    last_seen REAL
);
CREATE TABLE IF NOT EXISTS zone_events (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ts REAL NOT NULL,
    asset_id INTEGER,
    zone TEXT NOT NULL,
    event TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS alerts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ts REAL NOT NULL,
    asset_id INTEGER,
    rule TEXT NOT NULL,
    message TEXT
);
CREATE INDEX IF NOT EXISTS idx_obs_ts ON observations(ts);
