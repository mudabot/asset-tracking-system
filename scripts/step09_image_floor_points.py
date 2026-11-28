"""Step 9 on one picture: print the bottom-centre point of each detected box.
Usage: python scripts/step09_image_floor_points.py path/to/image.jpg
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import cv2
from src.detection.detector import AssetDetector
from src.localization.floor_point import floor_point

img = cv2.imread(sys.argv[1])
det = AssetDetector()
res = det.detect(img)
out = res.plot()
for xyxy, c in zip(res.boxes.xyxy.cpu().tolist(), res.boxes.cls.int().cpu().tolist()):
    fx, fy = floor_point(xyxy)
    cv2.circle(out, (int(fx), int(fy)), 6, (0, 0, 255), -1)
    print(det.model.names[c], int(fx), int(fy))
cv2.imwrite("step09_output.jpg", out)
