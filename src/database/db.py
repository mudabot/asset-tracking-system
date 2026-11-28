import sqlite3
from pathlib import Path

SCHEMA = Path(__file__).with_name("schema.sql")


def connect(path):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(path)


def init_db(path):
    conn = connect(path)
    conn.executescript(SCHEMA.read_text())
    conn.commit()
    return conn


def insert_observation(conn, ts, cam, track_id, cls, x_px, y_px, x_m=None, y_m=None):
    conn.execute(
        "INSERT INTO observations (ts, cam, track_id, class, x_px, y_px, x_m, y_m) "
        "VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
        (ts, cam, track_id, cls, x_px, y_px, x_m, y_m),
    )
    conn.commit()


def latest_observations(conn, limit=10):
    cur = conn.execute("SELECT * FROM observations ORDER BY ts DESC LIMIT ?", (limit,))
    return cur.fetchall()
