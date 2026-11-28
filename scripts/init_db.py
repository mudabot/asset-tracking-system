import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.config import load_yaml, ROOT
from src.database.db import init_db, insert_observation, latest_observations
import time

settings = load_yaml("settings.yaml")
db_path = ROOT / settings["database"]["path"]
conn = init_db(db_path)
insert_observation(conn, time.time(), "cam1", 1, "chair", 412, 530, 3.2, 1.8)
print("Test row read back:", latest_observations(conn, 1))
