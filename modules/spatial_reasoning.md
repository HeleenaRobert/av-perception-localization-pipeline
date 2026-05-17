# 🧭 Spatial Reasoning Module

## 📌 Overview

The spatial reasoning module transforms raw detections into **structured understanding of the environment**.

While detection identifies *what* is present, spatial reasoning answers:

> **"Where things are, how they relate to each other, and what the environment looks like around them."**

This module is the bridge between object recognition and scene understanding - and is directly relevant to the drivable region estimation and environment mapping problems in autonomous vehicle stacks.

---

## 🧠 Role in the System

Within the perception pipeline:

Input → Detection → [Spatial Reasoning] → Tracking → Interpretation → Decision

This stage provides context - enabling the system to move from object recognition to scene understanding.

---

## 🧩 Core Capabilities

### 🔹 1. Relative Positioning

Determines where objects are located in relation to each other and to a defined reference frame.

- Centroid-based positioning
- Coordinate mapping
- Region-based filtering

---

### 🔹 2. Distance Estimation

Computes spatial proximity between detected objects.

- Euclidean distance between centroids
- Threshold-based proximity analysis
- Violation flagging when distance falls below safe threshold

---

### 🔹 3. Region of Interest (ROI) Processing

Focuses computation on the relevant part of the scene - ignoring everything outside the area of interest.

- Polygonal ROI masking
- Lane region isolation
- Background suppression

---

### 🔹 4. Scene Structure Extraction

Builds an interpretable spatial structure of the environment.

- Lane boundary detection
- Drivable region estimation
- Segmented coverage maps (vegetation, road surface)

---

## ⚙️ Techniques Used

### 1. ROI Masking

```python
def region_of_interest(img):
    height = img.shape[0]
    polygon = np.array([
        [(200, height), (1100, height), (550, 250)]
    ])
    mask = np.zeros_like(img)
    cv2.fillPoly(mask, polygon, 255)
    return cv2.bitwise_and(img, mask)
```

A triangular polygon isolates the road region ahead - everything outside is zeroed out before edge detection runs.

This is a deliberate constraint-aware design decision: a fixed geometric mask rather than a learned segmentation approach.  
Reasons:

- No GPU required - runs on CPU in real time
- No training data required - geometry defined once
- Interpretable - the mask boundary is visible and adjustable
- Sufficient for structured road environments where lane geometry is predictable

The tradeoff: fixed geometry fails on curved roads or unusual camera angles. A learned approach would generalise better but at significantly higher compute cost.

---

### 2. Edge Detection + Hough Transform

```python
edges = cv2.Canny(gray, 50, 150)
roi = region_of_interest(edges)
lines = cv2.HoughLinesP(roi, 2, np.pi/180, 100,
                        minLineLength=40, maxLineGap=5)
```

Canny parameters (50, 150) define the low and high thresholds for the hysteresis step - edges with gradient above 150 are kept, below 50 are discarded, between 50-150 are kept only if connected to a strong edge.

HoughLinesP parameters:

- `rho=2` - distance resolution of the accumulator
- `threshold=100` - minimum votes to qualify as a line
- `minLineLength=40` - filters short noise segments
- `maxLineGap=5` - maximum gap to connect broken line segments

These values were tuned for highway/road video - different environments would require re-tuning.

---

### 3. Centroid-Based Distance Computation

For the social distancing monitor, detected person centroids are computed from bounding boxes and pairwise Euclidean distances calculated:

```python
distance = sqrt((x2-x1)² + (y2-y1)²)
if distance < threshold:
    flag_violation()
```

Simple, fast, and sufficient for 2D proximity analysis.  
Limitation: pixel distance is not metric distance - without camera calibration and depth information, the
pixel threshold is an approximation rather than a true physical distance measurement.

---

### 4. Color-Based Segmentation

For deforestation analysis, HSV color thresholds isolate green vegetation pixels from non-vegetation:

- Convert BGR → HSV
- Apply HSV range mask for green vegetation
- Count masked pixels as percentage of total frame

This is the simplest possible spatial analysis - no model, no training, just color space geometry. Effective for satellite and aerial imagery where vegetation has consistent spectral signatures.

---

## ⚖️ Engineering Considerations

### 🔹 Geometric vs Learned Approaches

| Method | Advantage | Limitation |
| --- | --- | --- |
| Fixed ROI mask | Fast, no training, interpretable | Fails on unusual geometry |
| Learned segmentation | Generalises better | Compute heavy, needs data |
| Color segmentation | Zero compute, no model | Environment dependent |
| Centroid distance | Simple, real-time | No metric depth |

The implementations here deliberately use geometric approaches where possible - matching the constraint-aware engineering principle that runs through the entire pipeline.

---

### 🔹 Camera Calibration Gap

All spatial reasoning here operates in pixel space, not metric space. True metric distance estimation requires:

- Camera intrinsic calibration (focal length, principal point)
- Extrinsic calibration (camera position relative to vehicle)
- Depth information (stereo, LiDAR, or monocular depth estimation)

This is a known gap - acknowledged, not hidden. In AV production systems, spatial reasoning operates in calibrated 3D space. These implementations demonstrate the reasoning structure; the calibration layer would sit between detection output and spatial computation.

---

### 🔹 Real-Time Performance

Geometric spatial reasoning (ROI masking, Hough transform, centroid distance) is computationally lightweight compared to detection. These operations run in microseconds per frame - they are not pipeline bottlenecks.

---

## 🧪 Implementations

---

### 🔗 Lane Detection Pipeline

End-to-end forward-camera pipeline demonstrating drivable region estimation - the core spatial reasoning problem in AV forward perception.

Pipeline: grayscale → Gaussian blur → Canny edge detection → ROI masking → Hough transform → slope-based lane classification → filled polygon over drivable path.

8 intermediate debug outputs saved per run - full pipeline inspection at every stage.

[View Repository](https://github.com/HeleenaRobert/lane-detection-opencv)

---

### 🔗 Social Distancing Monitor

Centroid-based spatial distance computation between detected persons - demonstrates proximity analysis and threshold-based violation detection in a real-time video pipeline.

The distance computation pattern here is directly applicable to vehicle proximity monitoring and collision warning systems.

[View Repository](https://github.com/HeleenaRobert/social-distancing-monitor)

---

### 🔗 Deforestation Analysis

HSV color segmentation applied to satellite/aerial imagery for vegetation coverage estimation across multiple time periods.

Demonstrates spatial analysis at the scene level rather than the object level - coverage percentage, pixel distribution, and change detection across images.

[View Repository](https://github.com/HeleenaRobert/deforestation-analysis)

---

## 🧩 System Integration

Spatial reasoning connects detection to higher-level understanding:

- **Detection → Spatial Reasoning**
  Bounding boxes and class labels become spatial scene elements - objects gain position, relationship, and context

- **Spatial Reasoning → Tracking**
  Consistent spatial reference enables meaningful frame-to-frame position comparison - tracking needs a coordinate system

- **Spatial Reasoning → Decision Systems**
  Distance violations, lane departures, and region breaches become actionable events

---

## ⚠️ Limitations

- All implementations operate in pixel space - no metric depth
- Fixed ROI geometry fails on non-standard road geometries
- Color segmentation is environment-dependent
- Camera calibration required for true 3D spatial reasoning
- Distance estimates are approximations without depth data

---

## 💡 Key Insight

> **Spatial reasoning is the transition from seeing objects to understanding the environment. Detection tells you what is there. Spatial reasoning tells you where it is, how far away it is, and what the space around it looks like. In autonomous vehicles, that transition is the difference between a camera and a perception system.**

---

## 👤 Author

**Heleena Robert**  
[GitHub](https://github.com/HeleenaRobert)
