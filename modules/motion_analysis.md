# 🧠 Motion & Pose Analysis Module

## 📌 Overview

The motion and pose analysis module extracts **structured motion and spatial state information** from tracked entities across frames.

While tracking maintains object identity over time, this module answers:

> **"What is the object doing, and how is it moving through space?"**

This stage introduces semantic and geometric understanding of motion - and is the layer most directly relevant to localization and mapping in autonomous vehicle pipelines.

---

## 🧠 Role in the System

Within the perception pipeline:

Input → Detection → Spatial Reasoning → Tracking → [Motion & Pose] → Decision

This module builds on temporal consistency to derive meaningful spatial interpretations - and feeds directly into the localization layer.

---

## 🗺️ Connection to Localization & Mapping

This is not just a pose estimation module.

Landmark-based spatial tracking is **structurally equivalent** to the sparse feature extraction stage in a Visual SLAM pipeline:

| Pose Tracking | Visual SLAM Equivalent |
| --- | --- |
| 33 body landmarks per frame | Sparse feature points per frame |
| Landmark X/Y/Z coordinates | 3D map points |
| Frame-to-frame landmark tracking | Feature association across keyframes |
| Joint angle computation | Relative pose estimation |
| Temporal angle history | Trajectory estimation |
| Multi-joint state estimation | Vehicle state estimation |

The difference is the subject - human body vs environment. The mathematical structure is the same.

In a SLAM pipeline, sparse features extracted from a camera feed are used to estimate relative camera pose between frames - building a map incrementally. In pose estimation, landmarks extracted from a body are used to estimate relative joint positions between frames - building a motion model incrementally.

Both are landmark detection → coordinate extraction → frame-to-frame association → state estimation pipelines.

---

## 🧩 Core Capabilities

### 🔹 1. Keypoint-Based Spatial Representation

Represents dynamic objects using structured landmarks with explicit spatial coordinates.

- 33-point pose landmarks via MediaPipe Pose
- X/Y/Z coordinate extraction per landmark per frame
- Skeletal connection mapping between landmarks

---

### 🔹 2. Spatial Relationship Modeling

Analyzes geometric relationships between landmarks.

- Joint angles via arctan2 vector computation (hip–knee–ankle, shoulder–elbow–wrist)
- Relative positioning of body segments
- Reference axis overlays (X/Y spatial frame)

---

### 🔹 3. Temporal State Estimation

Tracks how landmark positions and joint angles evolve over time.

- Frame-to-frame coordinate updates
- Angle progression tracking
- Motion history visualization and export

---

### 🔹 4. Multi-Level Analysis

Supports progressive levels of detail:

- Single-limb tracking
- Dual-limb symmetry analysis
- Full-body motion tracking
- Advanced HUD overlays with live angle history plots

---

## ⚙️ Techniques Used

### 1. Pose Estimation (MediaPipe)

MediaPipe Pose was selected over OpenPose and other alternatives for three reasons:

- Lightweight enough for real-time CPU inference
- 33-landmark model provides sufficient joint coverage
- Direct coordinate output without post-processing overhead

This mirrors the model selection reasoning in detection - constraints drive the choice, not benchmark rankings alone.

---

### 2. Coordinate-Based Angle Computation

```python
def calculate_angle(a, b, c):
    a, b, c = np.array(a), np.array(b), np.array(c)
    radians = np.arctan2(c[1]-b[1], c[0]-b[0]) - \
              np.arctan2(a[1]-b[1], a[0]-b[0])
    angle = np.abs(radians * 180.0 / np.pi)
    if angle > 180:
        angle = 360 - angle
    return angle
```

Three landmark coordinates → vector subtraction → arctan2 → angle in degrees. Clean, fast, no external dependencies beyond NumPy. This same computation underlies relative pose estimation in SLAM.

---

### 3. Temporal Aggregation

- Frame-wise angle updates stored as time-series
- History plots exported as PNG for post-analysis
- Live overlay rendered per frame on video output

---

## ⚖️ Engineering Considerations

### 🔹 MediaPipe vs Full Depth Sensing

MediaPipe provides normalized X/Y/Z coordinates - the Z axis is a relative depth estimate, not metric depth. For true 3D localization, a depth camera or stereo rig would be required. This is a known limitation, not an oversight - the system is designed for monocular video analysis where metric depth is not available.

---

### 🔹 Noise and Smoothing

Small errors in landmark detection propagate into angle calculations - a jittery wrist landmark produces jittery angle readings. In production AV systems, a Kalman filter would smooth state estimates. In these implementations, the raw angle is used - sufficient for analysis tasks, would need filtering for control tasks.

---

### 🔹 Real-Time Constraints

MediaPipe runs efficiently on CPU for single-person scenes. Multi-person scenarios increase compute load significantly - a known tradeoff documented in the benchmarking work.

---

## 🧪 Implementations

### 🔗 Human Pose Estimation

Detects and tracks 33 body landmarks using MediaPipe Pose. Outputs skeletal visualization and prints landmark coordinates (including hip positions) per frame.

The coordinate extraction here is the direct equivalent of sparse feature extraction in a localization pipeline.

[View Repository](https://github.com/HeleenaRobert/human-pose-estimation)

---

### 🔗 Golf Swing Analysis

Tracks ear, hip, and wrist landmarks across video frames. Computes swing angle relative to a defined X/Y spatial reference frame per frame - temporal pose tracking with angular state estimation over time.

The X/Y axis overlay acts as the spatial reference frame - equivalent to a world coordinate frame in a localization system.

[View Repository](https://github.com/HeleenaRobert/golf-swing-analysis)

---

### 🔗 Ice Skating Analysis

Four analysis modes: single-leg, dual-leg, full-body, and Pro HUD with live angle graph overlay and full angle history export.

Tracks hip-knee-ankle and shoulder-elbow-wrist joint angles across frames for both limbs - multi-joint temporal state estimation with symmetry analysis.

Structurally analogous to vehicle state estimation in AV: multiple sensor inputs, temporal tracking, state history, anomaly detection (asymmetry flagging).

[View Repository](https://github.com/HeleenaRobert/ice-skating-analysis)

---

## 🧩 System Integration

Motion analysis connects to both upstream and downstream modules:

- **Tracking → Motion Analysis**
  Consistent object identity enables meaningful frame-to-frame angle comparison - without tracking, pose data is per-frame noise, not temporal signal.

- **Motion Analysis → Localization**
  Landmark coordinates feed relative position estimates - the structural equivalent of how visual SLAM uses feature points to estimate camera pose between frames.

- **Motion Analysis → Decision Systems**
  Angle thresholds and motion patterns trigger behavioral events - posture-based alerts, anomaly detection, movement classification.

---

## ⚠️ Limitations

- Z coordinate is relative depth, not metric - monocular limitation
- Sensitive to occlusion and landmark detection failures
- No Kalman filtering in current implementations - suitable for analysis, not control
- Single-person optimized - multi-person degrades performance

---

## 💡 Key Insight

Pose estimation is not just a computer vision task.

> **It is landmark-based spatial state estimation - the same mathematical operation that underlies localization and mapping in autonomous vehicle systems. The subject changes. The structure does not.**

---

## 👤 Author

**Heleena Robert**  
[GitHub](https://github.com/HeleenaRobert)
