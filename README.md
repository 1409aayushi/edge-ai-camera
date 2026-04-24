# Edge AI Smart Camera System

## Overview

This project implements a **real-time edge AI pipeline** that performs on-device inference and streams detection results to a backend API.

The system is designed with a modular architecture to simulate **edge-device deployments (e.g., Raspberry Pi / Jetson Nano)** and explore **hardware-software co-design for low-latency inference**.

---

## Architecture

```
Camera → Inference Engine → API Server → Storage / Visualization
```

* **Camera Module**: Captures live video frames
* **Inference Module**: Runs detection logic (currently dummy, extendable to YOLO/TFLite)
* **Pipeline**: Orchestrates frame processing and API communication
* **Backend API**: Receives and logs detections

---

## Features

* Real-time video capture using OpenCV
* Modular and extensible inference pipeline
* REST API integration using Flask
* Config-driven architecture
* Designed for edge deployment scenarios

---

## Project Structure

```bash
.
├── configs
│   └── default.yaml
├── docs
├── Makefile
├── models
│   ├── classification
│   └── detection
├── README.md
├── requirements.txt
├── scripts
├── src
│   ├── api
│   │   └── app.py
│   ├── camera
│   │   └── capture.py
│   ├── inference
│   │   └── detector.py
│   ├── pipeline
│   │   └── main.py
│   └── utils
│       └── config.py
└── tests

14 directories, 9 files
```

---

## Current Status

* ✅ End-to-end pipeline working
* ✅ API communication established
* ✅ Modular architecture implemented
* ⚠️ Using dummy detection (real model integration in progress)

---

## How to Run

### 1. Start API server

```bash
python3 src/api/app.py
```

### 2. Run pipeline

```bash
python3 -m src.pipeline.main
```

---

## Sample Output

```
Detector initialized
Sent: {'object': 'person', 'confidence': 0.9}
```

---

## Future Work

* Integrate real-time object detection (YOLO / TensorFlow Lite)
* Add bounding box visualization
* Optimize for edge devices (Raspberry Pi / Jetson Nano)
* Deploy backend using Docker / Kubernetes

---

## Motivation

This project explores **edge AI systems design**, focusing on:

* low-latency inference
* modular system architecture
* hardware-software integration

---
