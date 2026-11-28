# Test Plan
| Test | Metric | Target |
|---|---|---|
| Place assets over grid points | Localization error (m), mean and 95th percentile | TBD after calibration |
| Scripted detection test | Per-class mAP, precision, recall | mAP50 above 0.80 (goal) |
| Scripted move of 10 assets | Map update latency | Under 1 s |
| Identical chair and desk identity test | ID switches, preservation rate | Report |
| Person walks in front of asset | Occlusion recovery | ID survives brief occlusion |
| 20-30 carry trajectories | Zone prediction accuracy | Report |
| Different lighting | mAP drop | Report |
