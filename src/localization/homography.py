import cv2
import numpy as np


def compute_homography(pixel_pts, floor_pts, method=0):
    """pixel_pts, floor_pts: lists of (x, y). Needs 4 or more pairs."""
    src = np.asarray(pixel_pts, dtype=np.float32)
    dst = np.asarray(floor_pts, dtype=np.float32)
    H, _ = cv2.findHomography(src, dst, method)
    return H


def pixel_to_floor(H, x_px, y_px):
    pt = np.array([[[x_px, y_px]]], dtype=np.float32)
    x_m, y_m = cv2.perspectiveTransform(pt, H)[0][0]
    return float(x_m), float(y_m)


def verification_error(H, pixel_pts, true_floor_pts):
    """Per-point distance (m) between predicted and measured floor positions."""
    errors = []
    for (px, py), (tx, ty) in zip(pixel_pts, true_floor_pts):
        x, y = pixel_to_floor(H, px, py)
        errors.append(float(np.hypot(x - tx, y - ty)))
    return errors
