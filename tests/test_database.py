import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.database.db import init_db, insert_observation, latest_observations


def test_insert_and_read(tmp_path):
    conn = init_db(tmp_path / "t.db")
    insert_observation(conn, 1.0, "cam1", 7, "chair", 100, 200, 1.5, 2.5)
    rows = latest_observations(conn, 1)
    assert len(rows) == 1
    assert rows[0][3] == 7 and rows[0][4] == "chair"
