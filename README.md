# 🔷 AV Perception & Localization Pipeline

![Banner](assets/banner.png)

**A system-level design repository connecting implemented perception, spatial reasoning, tracking, and decision systems to autonomous vehicle pipeline architecture.**

This is not a single application.  
It is a structured engineering document backed by real implementations - built to demonstrate how individual perception components connect into a complete, deployable system.

---

## 📌 Why This Repository Exists

Most CV and robotics portfolios demonstrate isolated capabilities - a detection model here, a tracking script there.

This repository answers a different question:

> **How do these components interact to form a complete perception system?**

The pipeline documented here mirrors the architecture used in:

- Autonomous vehicle perception stacks
- Robotics navigation systems
- Safety-critical embedded platforms

Every layer is backed by a real, published implementation.

---

## 🚗 Field-Deployed Systems

This perception pipeline is grounded in real vehicle deployments - not simulations.

**Autonomous Kart Safety & Monitoring System**  
Multi-sensor fusion across GPS, GSM, ultrasonic, and thermal sensors on a live racing vehicle. Fault detection logic, redundant power architecture, and iterative hardware debugging across multiple revisions.  
Won 2nd Place - National Electric Kart Championship 2018 (Innovation).  
[View Repository](https://github.com/HeleenaRobert/ekart-intelligent-safety-system)

**Smart Bike Safety System**  
Multi-node 434MHz RF safety architecture across two independent microcontrollers - prototype to road-tested production across 12 months. Ignition gated on simultaneous helmet, seat, and side-stand conditions.  
Won 1st Place - Ideathon-Hackathon Talent Trap 2017-2018.  
Published: IJRASET, Feb 2019.  
[View Repository](https://github.com/HeleenaRobert/smart-bike-safety-system)

**Two-Wheeler Accident Alert**  
GPS-free GSM triangulation, dual-protocol embedded design (I2C + SPI), and false-positive suppression logic for crash detection.  
Published: IOSR-JECE, Nov 2017.  
[View Repository](https://github.com/HeleenaRobert/gsm-triangulation-accident-alert)

> The sensors were real. The vehicles were running. The fault logic had to work.

---

## 🧠 System Pipeline

![Pipeline](assets/diagrams/pipeline.svg)

Each stage operates independently while contributing to a unified perception flow. The pipeline is modular - new components can be inserted without redesigning the entire system.

---

## 🧩 System Architecture

### 1. Detection Layer

Identifies objects and entities within a scene using deep learning models.

**Key Focus:**

- Model selection under real deployment constraints
- Accuracy vs latency tradeoffs
- Real-time inference on CPU and edge hardware

**Design Decision:**  
MobileNet-SSD was selected over YOLO variants for the crop disease detection system specifically because the Raspberry Pi deployment target had 1GB RAM. YOLO was evaluated and ruled out due to memory footprint. Model choice is not about best model - it is about best fit for constraints.

**Implementations:**

- [Object Detection Model Comparison](https://github.com/HeleenaRobert/object-detection-comparison) - YOLOv4, YOLOv5, MobileNet-SSD benchmarked
- [MobileNet-SSD Object Detection](https://github.com/HeleenaRobert/mobilenet-ssd-object-detection) - edge-optimised pipeline
- [Face Detection using OpenCV DNN](https://github.com/HeleenaRobert/face-detection-dnn) - ResNet SSD modular detector

---

### 2. Spatial Reasoning Layer

Transforms detections into meaningful spatial understanding of the environment.

**Key Focus:**

- Relative positioning and distance estimation
- Region of interest masking
- Scene structure extraction

**Design Decision:**  
The lane detection pipeline uses a fixed triangular ROI mask rather than a learned segmentation approach - a deliberate constraint-aware decision prioritising real-time performance on CPU without GPU acceleration. Geometry-based reasoning is fast, interpretable, and sufficient for structured road environments.

**Implementations:**

- [Lane Detection Pipeline](https://github.com/HeleenaRobert/lane-detection-opencv) - ROI masking, Hough transform, drivable region estimation
- [Social Distancing Monitor](https://github.com/HeleenaRobert/social-distancing-monitor) - centroid-based spatial distance computation
- [Deforestation Analysis](https://github.com/HeleenaRobert/deforestation-analysis) - HSV segmentation, pixel-level coverage estimation

---

### 3. Tracking Layer

Maintains object continuity and identity across frames.

**Key Focus:**

- Temporal consistency
- Motion trajectory estimation
- Speed vs accuracy tradeoffs across tracker types

**Design Decision:**  
Seven trackers were implemented and benchmarked rather than defaulting to one. CSRT for accuracy-critical tasks, MOSSE for real-time low-latency, KCF as the balanced default. The right tracker depends on the deployment constraint - not on which tracker scores highest on a benchmark dataset.

**Implementations:**

- [Object Tracking System](https://github.com/HeleenaRobert/object-tracking-opencv) - CSRT, KCF, MOSSE, MIL, BOOSTING, TLD, MEDIANFLOW

---

### 4. Motion & Pose Analysis Layer

Extracts structured motion patterns and spatial state from tracked entities.

**Key Focus:**

- Landmark-based spatial coordinate extraction
- Joint angle computation over time
- Temporal state estimation

**Design Decision:**  
Pose estimation using MediaPipe tracks 33 landmarks per frame - extracting X/Y/Z coordinates and computing joint angles across a defined spatial reference frame. This is structurally equivalent to sparse feature extraction in a visual SLAM pipeline, where landmark positions feed relative localization estimates. The subject differs - human body vs environment - the mathematical structure does not.

**Implementations:**

- [Human Pose Estimation](https://github.com/HeleenaRobert/human-pose-estimation) - 33-landmark detection, coordinate extraction
- [Golf Swing Analysis](https://github.com/HeleenaRobert/golf-swing-analysis) - angular state estimation across spatial reference frame
- [Ice Skating Analysis](https://github.com/HeleenaRobert/ice-skating-analysis) - multi-joint temporal state tracking, 4 analysis modes

---

### 5. Decision & Event Systems Layer

Converts perception outputs into actions, alerts, or control signals.

**Key Focus:**

- FSM-based event detection
- False positive suppression
- Real-time embedded response

**Design Decision:**  
The Kart Safety System implements a multi-condition FSM where ignition failure, mid-track stoppage, and kill-switch each trigger independent GSM alerts with live GPS coordinates. A single threshold breach on a rough track surface must not trigger an emergency alert - false positive suppression was not optional, it was a safety requirement.  
This is the same design principle behind AV fault detection logic : multi-condition validation before action.

**Implementations:**

- [Intrusion Detection System](https://github.com/HeleenaRobert/intrusion-detection-opencv) - background subtraction, motion-based alerts
- [Blink Detection System](https://github.com/HeleenaRobert/blink-detector) - EAR-based state transition logic
- [Kart Safety & Monitoring](https://github.com/HeleenaRobert/ekart-intelligent-safety-system) - FSM, GSM alerts, GPS, sensor fusion on live vehicle
- [Smart Bike Safety System](https://github.com/HeleenaRobert/smart-bike-safety-system) - multi-node RF, ignition gating, road-tested production

---

## ⚙️ Design Principles

**Modular Architecture**  
Each perception capability is implemented as an independent module - reusable, scalable, and independently optimisable.

**Constraint-Aware Engineering**  
Every model and system design decision is influenced by real deployment constraints - compute limits, latency requirements, memory footprint, and edge vs desktop environments.

**Separation of Concerns**  
Detection, spatial reasoning, tracking, and decision logic are treated as distinct layers. Mixed logic creates rigid systems that are hard to debug and impossible to scale.

**Temporal Consistency**  
Understanding the world requires continuity across frames, not just single-frame predictions. Meaning emerges over time.

**Debugging from Hardware Up**  
On real vehicle platforms, wiring decisions affect sensor reads, timing constraints on embedded loops determine system safety, and fault isolation must go from component to system level.  
This engineering instinct runs through every layer of this pipeline.

---

## 🗺️ Connection to Localization & Mapping

The Motion & Pose Analysis layer has direct structural relevance to localization and mapping pipelines in autonomous vehicles:

| Pose Tracking | Visual SLAM Equivalent |
| --------------- | ------------------------ |
| 33 body landmarks per frame | Sparse feature points per frame |
| Landmark X/Y/Z coordinates | 3D map points |
| Frame-to-frame landmark tracking | Feature association across keyframes |
| Joint angle computation | Relative pose estimation |
| Temporal angle history | Trajectory estimation |
| Multi-joint state estimation | Vehicle state estimation |

The difference is the subject - human body vs environment. The mathematical structure is the same.

---

## 📈 Future Extensions

- Sensor fusion - camera + IMU + GPS
- Multi-camera perception systems
- Depth estimation integration
- Real-time pipeline integration end-to-end
- GPU acceleration and optimisation

---

## 🔗 All Implementations

→ [Full Project References](references.md)

---

## 💡 Key Insight

> **A perception system becomes meaningful only when its components are understood not in isolation, but in relation to each other - and in relation to the physical world they are deployed in.**

---

## 👤 Author

**Heleena Robert**  
[GitHub](https://github.com/HeleenaRobert) | [Portfolio](https://heleena-engineering-portfolio.vercel.app)

---
