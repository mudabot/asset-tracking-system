from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[1]


def load_yaml(name):
    with open(ROOT / "config" / name, "r") as f:
        return yaml.safe_load(f)
