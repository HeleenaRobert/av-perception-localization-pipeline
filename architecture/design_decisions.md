# ⚙️ Design Decisions & Engineering Tradeoffs

## 📌 Purpose

This document outlines the key engineering decisions made across the perception system and the reasoning behind them.

These are not theoretical choices - each decision was made in the context of a real implementation, real hardware constraints, or a real deployment environment.

> **"Practical performance under constraints is more valuable than theoretical optimality."**

---

## 🔍 1. Model Selection - MobileNet-SSD over YOLO

### Context

The crop disease detection system required a model deployable on a Raspberry Pi for real-time field inference.

### Evaluation Process

- **YOLOv4** - evaluated, ruled out. Memory footprint ~245MB, too large for 1GB Raspberry Pi RAM alongside OS and camera feed.
- **YOLOv5s** - evaluated, borderline. Inference too slow on CPU-only Pi for real-time detection on field equipment.
- **MobileNet-SSD** - selected. ~67MB footprint, fast CPU inference, sufficient accuracy for leaf disease classification.

### Decision

MobileNet-SSD for edge deployment. YOLO variants reserved for desktop/GPU environments.

### Tradeoff

| Factor | MobileNet-SSD | YOLO |
| --- | --- | --- |
| Speed | High | Moderate |
| Accuracy | Medium | High |
| Model Size | ~67MB | ~245MB |
| Edge Suitability | High | Low |

### Insight

Model choice is not about which model scores highest on COCO benchmarks. It is about which model works within the deployment constraints of the actual hardware. The benchmark leaderboard is irrelevant if the model doesn't fit in RAM.

---

## 🧭 2. Fixed ROI Mask over Learned Segmentation

### Context

The lane detection pipeline needed to isolate the road region ahead without GPU acceleration - running on CPU in real time.

### Evaluation Process

- **Learned segmentation** (DeepLab, SegNet) - evaluated, rejected. Requires GPU for real-time performance, needs training data, adds significant pipeline complexity.
- **Fixed geometric ROI mask** - selected. Triangular polygon defined once, applied every frame in microseconds, fully interpretable and adjustable.

### Decision

Fixed triangular ROI mask for structured road environments.

### Tradeoff

| Approach | Advantage | Limitation |
| --- | --- | --- |
| Fixed ROI mask | Fast, no training, interpretable | Fails on unusual geometry |
| Learned segmentation | Generalises better | Compute heavy, needs data |

### Insight

For structured environments where geometry is predictable, a fixed geometric constraint is faster, more interpretable, and easier to debug than a learned approach. Complexity should be added only when simpler methods fail.

---

## 🧩 3. Modular Architecture over Monolithic Scripts

### Context

Early versions of these pipelines combined detection, tracking, and reasoning in single scripts. Debugging was difficult - a tracking failure looked like a detection failure looked like a display bug.

### Decision

Separate each capability into independent modules with clean input/output contracts:

- `utils/dnn_face_utils.py` - detection only
- `utils/blur_utils.py` - post-processing only
- `utils/lane_utils.py` - spatial reasoning only
- `utils/helper_functions.py` - tracking utilities only

### Tradeoff

| Approach | Advantage | Limitation |
| --- | --- | --- |
| Monolithic | Simpler initial build | Hard to debug, impossible to scale |
| Modular | Reusable, debuggable, scalable | Slightly more setup |

### Insight

Modularity is not an architectural preference - it is a debugging requirement. When a pipeline fails, you need to know which stage failed. Mixed logic makes that impossible.

---

## ⏱️ 4. Detection Every N Frames, Tracking Every Frame

### Context

Running full DNN detection on every frame at 30fps is not feasible on CPU - MobileNet-SSD at 80-150ms per frame limits output to 6-12fps at best.

### Decision

Run detection every N frames (N=5-10) to initialize and periodically reset trackers. Run tracking every frame - MOSSE at ~2ms per frame, KCF at ~10ms.

### Tradeoff

| Approach | Advantage | Limitation |
| --- | --- | --- |
| Detection every frame | Highest accuracy | Too slow for real-time |
| Tracking only | Very fast | Drift without reset |
| Detection every N + tracking | Balanced | Slight lag on new objects |

### Insight

This is the standard approach in production CV pipelines. Detection is expensive and accurate. Tracking is cheap and approximate. Use each where it fits.

---

## 🧠 5. MediaPipe over OpenPose for Pose Estimation

### Context

The golf swing and ice skating analysis projects required real-time pose estimation on video without GPU acceleration.

### Evaluation Process

- **OpenPose** - evaluated, rejected. Requires GPU for real-time performance, complex setup, large dependency footprint.
- **MediaPipe Pose** - selected. Runs on CPU in real time, 33-landmark model, direct coordinate output, minimal setup.

### Decision

MediaPipe Pose for all pose estimation implementations.

### Tradeoff

| Factor | MediaPipe | OpenPose |
| --- | --- | --- |
| CPU real-time | ✅ Yes | ❌ No |
| Setup complexity | Low | High |
| Landmark count | 33 | 25 (BODY_25) |
| GPU required | No | Yes (real-time) |

### Insight

The constraint - CPU only, real-time, minimal setup - made MediaPipe the clear choice. OpenPose would be appropriate with GPU availability and higher landmark accuracy requirements.

---

## 🔄 6. Seven Trackers Benchmarked, Not One Assumed

### Context

The object tracking system needed to demonstrate tracker selection reasoning, not just pick the most commonly recommended option.

### Decision

Implement all seven available OpenCV legacy trackers as independent modules plus a side-by-side comparison runner - making tradeoffs visible rather than stated.

### Selection Framework

- **CSRT** → accuracy-critical, speed is secondary
- **KCF** → balanced default for general use
- **MOSSE** → real-time, tight latency budget
- **MEDIANFLOW** → smooth short sequences
- **MIL** → less jitter than BOOSTING
- **BOOSTING / TLD** → baseline / experimental only

### Insight

Tracker selection is a deployment decision, not a performance ranking. The comparison runner exists so the tradeoffs can be observed directly - not just read about.

---

## 🔋 7. Power Management in Embedded Decision Systems

### Context

The accident alert system runs on a 12V vehicle supply. The GSM module draws significant current when active.

### Decision

Keep GSM module powered OFF until crash is confirmed. Programmatically power on only after the 10-second temporal validation window confirms a genuine event.

### Tradeoff

| Approach | Advantage | Limitation |
| --- | --- | --- |
| GSM always on | Instant alert capability | High continuous current draw |
| GSM on-demand | Low power consumption | ~3s GSM boot delay on trigger |

### Insight

In embedded safety systems, power management is not a comfort feature - it is a reliability requirement.
A system that drains its battery during normal operation
will not be available when needed. The 3-second boot
delay is an acceptable tradeoff for continuous operation.

---

## ⚖️ 8. Temporal Validation Before Alert Trigger

### Context

The accident alert system triggers on gyro axis breach.
Road vibration and rough surfaces produce frequent
threshold breaches that are not crash events.

### Decision

10-second confirmation window after breach detection:

- Breach detected → start timer
- Still breached after 10s → genuine crash → alert
- Resolved within 10s → road vibration → suppress

### Tradeoff

| Approach | Advantage | Limitation |
| --- | --- | --- |
| Immediate trigger | Fastest response | High false positive rate |
| Temporal validation | Reliable, low false positives | 10s delay on genuine crash |

### Insight

For safety-critical systems, a false alert is not just an inconvenience - it erodes trust in the system. A system that cries wolf gets ignored. The 10-second window was tuned empirically on road test data - short enough to catch genuine crashes, long enough to filter vibration.

---

## 🔵 9. Acknowledged Gaps - Pixel Space vs Metric Space

### Context

All spatial reasoning implementations operate in pixel space, not metric space.

### Decision

Acknowledge this explicitly rather than obscure it. Document what camera calibration would add and where it would connect to the pipeline.

### What calibration would enable

- True metric distance between objects
- 3D bounding box positioning
- Map-relative localization

### Insight

Knowing what your system cannot do - and why - is as important as knowing what it can. A production AV system would have camera intrinsic and extrinsic calibration as a prerequisite. These implementations demonstrate the reasoning structure; calibration is the layer that makes distances real.

---

## 💡 Final Takeaway

> **Engineering decisions are only as good as the reasoning behind them. A strong system is not defined by the most advanced components - it is defined by thoughtful tradeoffs, honest acknowledgment of limitations, and constraint-aware choices that actually work in the deployment environment.**

---

## 👤 Author

**Heleena Robert**  
[GitHub](https://github.com/HeleenaRobert)