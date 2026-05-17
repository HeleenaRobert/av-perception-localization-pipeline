# 🔄 Tracking Module

## 📌 Overview

The tracking module maintains **object continuity and identity across frames** - enabling the system to understand motion, persistence, and behaviour over time.

While detection identifies objects in individual frames, tracking answers:

> **"Is this the same object as before, where is it going, and how fast?"**

Tracking introduces the temporal dimension - without which perception is a series of disconnected snapshots rather than a continuous understanding of the world.

---

## 🧠 Role in the System

Within the perception pipeline:

Input → Detection → Spatial Reasoning → [Tracking] → Motion Analysis → Decision

Tracking is the connective layer between spatial understanding and motion analysis. It provides the temporal continuity that makes pose estimation, behaviour detection, and event systems meaningful.

---

## 🧩 Core Capabilities

### 🔹 1. Object Persistence

Maintains consistent identity of objects across frames.

- Same object, same bounding box identity across time
- Tracks position updates frame-to-frame
- Handles temporary occlusion within tracker limits

---

### 🔹 2. Motion Trajectory Estimation

Captures how objects move within the scene over time.

- Position history across frames
- Direction and displacement estimation
- Velocity inference from frame-to-frame delta

---

### 🔹 3. Reduced Detection Overhead

Running full detection on every frame is expensive. Tracking reduces this cost:

- Detection initializes and periodically resets trackers
- Tracking maintains object state between detection runs
- Net effect: detection runs less frequently,
  pipeline throughput increases

---

### 🔹 4. Multi-Tracker Comparative Analysis

Rather than assuming one tracker fits all tasks, seven trackers were implemented and benchmarked:

| Tracker | Speed | Accuracy | Robustness | Best For |
| --- | --- | --- | --- | --- |
| CSRT | Slow | Best | Strong | Accuracy-critical tasks |
| KCF | Fast | Good | Moderate | Balanced default |
| MOSSE | Fastest | Lower | Fragile | Real-time, low latency |
| MIL | Medium | Medium | Okay | Less jitter than BOOSTING |
| BOOSTING | Slow | Low | Weak | Baseline / legacy |
| MEDIANFLOW | Medium | High | Weak on occlusion | Smooth short sequences |
| TLD | Very slow | Medium | Fragile | Academic / experimental |

This is the same benchmarking discipline applied in detection - evaluate the tradeoffs before committing to a choice. The right tracker is deployment-context dependent.

---

## ⚙️ Techniques Used

### 1. Tracking-by-Detection

The standard pattern used across implementations:

```python
# Detection initializes the tracker
tracker = cv2.TrackerCSRT_create()
ret, frame = video.read()
bbox = cv2.selectROI("Select Object", frame, False)
tracker.init(frame, bbox)

# Tracking maintains state across frames
while True:
    ret, frame = video.read()
    success, box = tracker.update(frame)

    if success:
        x, y, w, h = [int(v) for v in box]
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
    else:
        cv2.putText(frame, "Tracking Failure", (50, 80),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
```

Detection provides the initial bounding box. Tracking updates it every frame until failure or reset. On failure - the system can re-trigger detection to reinitialize rather than losing the object permanently.

---

### 2. Tracker Selection Logic

The selection framework used across implementations:

- **Need highest accuracy, speed is secondary?** → CSRT
- **Need real-time performance on CPU?** → MOSSE
- **Need a balanced default for general use?** → KCF
- **Running on edge hardware with tight latency budget?** → MOSSE or KCF
- **Researching tracker behaviour?** → Run all seven, compare

This is not a ranking - it is a decision framework. Each tracker has a context where it is the right choice.

---

## ⚖️ Engineering Considerations

### 🔹 The Drift Problem

All classical trackers drift over time. As frames accumulate, small errors in bounding box updates compound - the tracked region gradually shifts away from the actual object.

Mitigation strategies:

- Periodic re-detection to reset tracker state
- Confidence monitoring - flag low-confidence updates
- Multi-tracker voting - run multiple trackers, use consensus position

In AV systems, tracker drift is managed through sensor fusion - camera tracking corrected by LiDAR or radar ground truth at defined intervals.

---

### 🔹 Occlusion Handling

When an object is temporarily hidden, classical trackers either lose it or continue predicting based on last known state. Neither is reliable beyond a few frames.

This is a fundamental limitation of appearance-based classical tracking - it has no model of the world, only of the object's appearance in the last frame.

Deep learning-based trackers (DeepSORT, ByteTrack) handle occlusion significantly better through re-identification features - a natural next step beyond these implementations.

---

### 🔹 Scale and Rotation Sensitivity

KCF and MOSSE are sensitive to scale changes and rotation - if an object moves significantly closer or rotates, the tracker loses lock. CSRT handles scale changes better at the cost of speed.

This tradeoff directly maps to AV tracking requirements: fast-moving objects at varying distances need robust scale-adaptive tracking, not the fastest tracker available.

---

## 🧪 Implementations

### 🔗 Object Tracking System

Seven trackers implemented as independent modules plus a side-by-side multi-tracker comparison runner with FPS overlays and documented performance analysis.

The comparison runner is the key contribution - it makes the tradeoffs visible rather than stated. You can watch CSRT and MOSSE track the same object simultaneously and see exactly where each one succeeds and fails.

[View Repository](https://github.com/HeleenaRobert/object-tracking-opencv)

---

## 🧩 System Integration

Tracking connects perception across time:

- **Detection → Tracking**
  Detection provides initial bounding boxes - tracking maintains them between detection runs

- **Spatial Reasoning → Tracking**
  Spatial coordinate system provides the reference frame within which tracking positions are meaningful

- **Tracking → Motion Analysis**
  Consistent object identity across frames enables meaningful angle computation and pose tracking - without tracking, pose data is per-frame noise

- **Tracking → Decision Systems**
  Persistent object identity enables event detection - an object must be tracked across frames before its behaviour can trigger a decision

---

## ⚠️ Limitations

- Classical trackers drift over long sequences
- Occlusion handling is weak - object loss on extended occlusion
- Scale and rotation sensitivity varies by tracker
- No re-identification capability - lost objects cannot be re-associated after significant occlusion
- Performance degrades significantly with multiple simultaneous objects

---

## 💡 Key Insight

> **Tracking transforms perception from a series of disconnected observations into a continuous model of the world. Without it, every frame is the first frame. With it, the system begins to understand not just what is there - but what has been there, where it came from, and where it is going.**

---

## 👤 Author

**Heleena Robert**  
[GitHub](https://github.com/HeleenaRobert)
