# Classroom Asset Tracking System

AI-based classroom asset tracking, localization, and movement prediction (classroom edition).

**Group members:** Mudasir Ayuba, Damoah Mensah Jude, Saka Yayra Sonya

Pipeline: camera -> YOLO detection -> ByteTrack -> floor point -> homography -> asset registry -> SQLite -> Kalman/zone prediction -> rules -> dashboard.

## Core classes
Student desk, student chair, projector, laptop. Optional: person, backpack.

## Setup
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python scripts/init_db.py        # Step 5: creates data/asset_tracking.db
pytest                           # runs the tests
```

## Folder guide
| Folder | Purpose |
|---|---|
| config/ | Camera, zone, and system settings (YAML) |
| data/ | Datasets, videos, calibration data (not committed) |
| notebooks/ | Colab notebooks (training, quick tests) |
| models/ | Weights (not committed; see below) |
| runs/ | Training outputs (not committed) |
| src/ | Application code |
| scripts/ | Small runnable scripts |
| docs/ | Scope, floor plan, test plan |
| tests/ | Automated tests |

## Large files
Datasets, videos, and `.pt` weights are ignored by git. Keep them in Google Drive and record the location and the weights version here:

- Dataset folder: _add Drive link_
- Current weights (`best.pt`): _add Drive link and training date_

## Roadmap progress
- [x] Step 5: project set up (repo, config, SQLite schema)
- [ ] Steps 7-9: detection, tracking, floor point
- [ ] Steps 10-12: homography, verification, live map
- [ ] Steps 13-17: custom detection
