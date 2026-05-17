# 🧠 System Overview: Data Flow & Technical Architecture

## 📌 Purpose

This document goes one level deeper than the README pipeline overview.

It describes:

- what data flows between each stage
- what format that data takes
- where the computational bottlenecks sit
- what the memory and latency characteristics look like
- where the system would need extension for production AV deployment

---

## 🔁 Pipeline Data Flow

![Data Flow](/assets/diagrams/dataflow.svg)

---

## 📊 Computational Cost Profile

| Stage | Relative Cost | Bottleneck? | Notes |
| --- | --- | --- | --- |
| Detection | HIGH | ✅ Yes | DNN forward pass dominates |
| Spatial Reasoning | LOW | ❌ No | Geometric ops, microseconds |
| Tracking | LOW–MEDIUM | ❌ No | CSRT slower, MOSSE fastest |
| Motion & Pose | MEDIUM | Partial | MediaPipe adds overhead |
| Decision | VERY LOW | ❌ No | Pure logic, negligible cost |

**Implication:** Optimising detection latency has the highest leverage on overall pipeline throughput. Everything else is fast.

---

## 🧮 Data Types Per Stage

### Detection Output

```python
# Per detection
{
    "class_id": int,          # COCO class index (0-79)
    "confidence": float,      # 0.0 - 1.0
    "bbox": (x1, y1, x2, y2) # pixel coordinates, int
}
```

### Spatial Reasoning Output

```python
# Lane detection
{
    "left_lane": [(x1,y1), (x2,y2)],   # extrapolated line
    "right_lane": [(x1,y1), (x2,y2)],  # extrapolated line
    "drivable_polygon": [pts]           # filled region
}

# Distance monitoring
{
    "centroid": (cx, cy),     # pixel coordinates
    "distance": float,        # Euclidean, pixel space
    "violation": bool         # below threshold flag
}
```

### Tracking Output

```python
# Per tracked object
{
    "bbox": (x, y, w, h),    # updated pixel coordinates
    "success": bool,          # tracking confidence flag
    "tracker_type": str       # CSRT / KCF / MOSSE etc.
}
```

### Motion & Pose Output

```python
# Per landmark per frame
{
    "landmark_id": int,       # 0-32 (MediaPipe index)
    "x": float,               # normalized 0.0-1.0
    "y": float,               # normalized 0.0-1.0
    "z": float,               # relative depth estimate
    "visibility": float       # landmark confidence
}

# Per joint angle per frame
{
    "joint": str,             # e.g. "left_knee"
    "angle": float,           # degrees, 0-180
    "frame": int              # frame index
}
```

### Decision Output

```python
# Event trigger
{
    "event_type": str,        # "intrusion" / "crash" / "blink"
    "timestamp": float,       # seconds from start
    "confirmed": bool,        # passed temporal validation
    "action": str             # "alert" / "gsm" / "relay"
}
```

---

## ⚡ Latency Characteristics

Approximate per-frame processing times on CPU (Intel i5/i7, no GPU acceleration):

| Stage | Approximate Latency |
| --- | --- |
| Detection (MobileNet-SSD) | 80–150ms |
| Detection (YOLOv4) | 200–400ms |
| Detection (YOLOv5s ONNX) | 100–200ms |
| Spatial Reasoning (geometric) | <5ms |
| Tracking (MOSSE) | ~2ms |
| Tracking (CSRT) | ~30ms |
| Tracking (KCF) | ~10ms |
| Pose Estimation (MediaPipe) | 20–40ms |
| Decision Logic | <1ms |

**Real-time threshold:** 33ms per frame for 30fps.

Only geometric spatial reasoning, MOSSE tracking, and decision logic comfortably meet this threshold alone. Detection is the primary constraint on real-time performance.

**Practical pipeline strategy:**

- Run detection every N frames (N=5–10)
- Run tracking every frame
- Run pose analysis every frame on tracked regions
- Run decision logic every frame

This reduces effective detection load by 5–10× while maintaining per-frame output.

---

## 💾 Memory Footprint

| Component | Approximate Memory |
| --- | --- |
| MobileNet-SSD model | ~67MB |
| YOLOv4 weights | ~245MB |
| YOLOv5s ONNX | ~28MB |
| MediaPipe Pose | ~6MB |
| OpenCV trackers | <1MB each |
| Frame buffer (1080p BGR) | ~6MB |

**Edge deployment constraint:**
Raspberry Pi 4 with 4GB RAM can run MobileNet-SSD + MediaPipe Pose simultaneously with headroom. YOLOv4 would consume >50% of available RAM - not practical for real-time edge deployment.

---

## 🔌 Pipeline Integration Points

### Where New Modules Would Connect

**Between Detection and Spatial Reasoning:**

- Depth estimation (monocular or stereo)
- Camera calibration layer (pixel → metric space conversion)
- 3D bounding box lifting

**Between Tracking and Motion Analysis:**

- Kalman filter for landmark smoothing
- Re-identification module (DeepSORT/ByteTrack)
- Multi-object tracking state management

**Between Motion Analysis and Decision:**

- Behaviour classification model
- Anomaly detection layer
- Trajectory prediction (intent estimation)

**Parallel to entire pipeline:**

- IMU sensor fusion
- LiDAR point cloud integration
- HD map localization layer

---

## 🚗 Gap to Production AV Deployment

This pipeline demonstrates the perception reasoning structure. The gaps to a production AV system are known and explicit:

| This Pipeline | Production AV Equivalent |
| --- | --- |
| Pixel-space distance | Calibrated metric distance |
| Monocular relative depth | Stereo / LiDAR metric depth |
| Classical trackers | DeepSORT / ByteTrack + sensor fusion |
| Fixed ROI geometry | Learned semantic segmentation |
| Single camera | Multi-camera surround perception |
| CPU inference | GPU / dedicated inference hardware |
| No map layer | HD map + localization integration |

These are architectural extension points, not fundamental redesigns. The pipeline structure, data flow, and engineering reasoning remain valid at production scale.

---

## 💡 Key Takeaway

> **A perception pipeline is defined by what flows between its stages - not just what each stage does in isolation. Understanding the data types, latency characteristics, and integration points is what separates a collection of scripts from a system design.**

---

## 👤 Author

**Heleena Robert**  
[GitHub](https://github.com/HeleenaRobert)
