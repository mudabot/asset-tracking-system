def floor_point(xyxy):
    """Bottom-centre of a box [x1, y1, x2, y2], in pixels."""
    x1, y1, x2, y2 = xyxy
    return (x1 + x2) / 2, y2
