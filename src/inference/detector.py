class Detector:
    def __init__(self):
        print("Detector initialized")

    def detect(self, frame):
        # dummy detection for now
        return [
            {"label": "person", "confidence": 0.9}
        ]