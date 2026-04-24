import requests
import time

from src.camera.capture import Camera
from src.inference.detector import Detector
from src.utils.config import Config

config = Config()

interval = config.get("pipeline.interval", 1)
API_URL = f"http://localhost:{config.get('api.port')}{config.get('api.endpoint')}"


def main():
    camera = Camera()
    detector = Detector()

    try:
        while True:
            frame = camera.get_frame()
            if frame is None:
                continue

            results = detector.detect(frame)

            for r in results:
                if "label" not in r or "confidence" not in r:
                    continue

                payload = {
                    "object": r["label"],
                    "confidence": r["confidence"]
                }

                try:
                    requests.post(API_URL, json=payload, timeout=2)
                    print(f"Sent → {payload['object']} ({payload['confidence']:.2f})")
                except Exception as e:
                    print("Error:", e)

            time.sleep(interval)

    except KeyboardInterrupt:
        print("\nStopping pipeline...")
        camera.release()


if __name__ == "__main__":
    main()