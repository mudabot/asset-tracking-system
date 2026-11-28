import sys
from pathlib import Path

import pytest

pytest.importorskip("cv2")
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.localization.homography import compute_homography, pixel_to_floor, verification_error
from src.localization.floor_point import floor_point


def test_floor_point():
    assert floor_point([10, 20, 30, 60]) == (20.0, 60)


def test_homography_round_trip():
    pixel = [(100, 400), (500, 400), (500, 100), (100, 100)]
    floor = [(0, 0), (2, 0), (2, 1.5), (0, 1.5)]
    H = compute_homography(pixel, floor)
    x, y = pixel_to_floor(H, 300, 250)
    assert abs(x - 1.0) < 1e-3 and abs(y - 0.75) < 1e-3
    assert max(verification_error(H, pixel, floor)) < 1e-3
