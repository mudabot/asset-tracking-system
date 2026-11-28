from ultralytics import YOLO


class AssetDetector:
    def __init__(self, weights="yolo26n.pt", classes=(0, 24, 56, 63), conf=0.4, tracker="bytetrack.yaml"):
        self.model = YOLO(weights)
        self.classes = list(classes)
        self.conf = conf
        self.tracker = tracker

    def detect(self, frame):
        return self.model.predict(frame, classes=self.classes, conf=self.conf, verbose=False)[0]

    def track(self, frame):
        return self.model.track(frame, persist=True, tracker=self.tracker,
                                classes=self.classes, conf=self.conf, verbose=False)[0]
