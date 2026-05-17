# 🔗 Project References

## 📌 Overview

This document links all implementation repositories corresponding to each module in the perception pipeline.

Each project is a real, standalone implementation - not a demo or tutorial reproduction. The system-level repository connects them into a coherent pipeline architecture.

---

## 🎯 Detection Systems

### 🔹 Object Detection Model Comparison

Benchmarks YOLOv4, YOLOv5s, YOLOv4-Tiny, and MobileNet-SSD on the same input image using OpenCV DNN - side-by-side accuracy, speed, and model size comparison.

The benchmarking discipline applied before any model selection decision in this pipeline.

[View Repository](https://github.com/HeleenaRobert/object-detection-comparison)

---

### 🔹 MobileNet-SSD Object Detection

Lightweight detection pipeline using OpenCV DNN. The same model and preprocessing pipeline used in the field-deployed crop disease detection system on Raspberry Pi.

[View Repository](https://github.com/HeleenaRobert/mobilenet-ssd-object-detection)

---

### 🔹 YOLOv4 & YOLOv4-Tiny Object Detection

High-accuracy detection using Darknet-trained weights via OpenCV DNN. YOLOv4-Tiny included for edge/real-time comparison against the full model.

[View Repository](https://github.com/HeleenaRobert/yolov4-object-detection)

---

### 🔹 YOLOv5 Object Detection (ONNX)

YOLOv5s inference via ONNX format and OpenCV DNN - no PyTorch required at inference time. Framework-agnostic deployment pattern.

[View Repository](https://github.com/HeleenaRobert/yolov5-object-detection)

---

### 🔹 Face Detection using OpenCV DNN

ResNet SSD-based face detector with modular utility functions. Demonstrates the same DNN inference pattern applied to a specialized detection task.

[View Repository](https://github.com/HeleenaRobert/face-detection-dnn)

---

### 🔹 OpenCV DNN Image Classifier

DenseNet-121 classification via OpenCV DNN with CLI batch mode and Streamlit web interface. Same inference pipeline extended to classification rather than detection.

[View Repository](https://github.com/HeleenaRobert/opencv-dnn-image-classifier)

---

## 🧭 Spatial Reasoning Systems

### 🔹 Lane Detection Pipeline

End-to-end forward-camera pipeline for drivable region estimation - the core spatial reasoning problem in AV forward perception.

Pipeline: grayscale → Gaussian blur → Canny → ROI mask → Hough transform → slope classification → drivable polygon. 8 intermediate debug outputs saved per run.

[View Repository](https://github.com/HeleenaRobert/lane-detection-opencv)

---

### 🔹 Social Distancing Monitor

Centroid-based spatial distance computation between detected persons - proximity analysis and threshold-based violation detection in a real-time video pipeline.

Distance computation pattern directly applicable to vehicle proximity monitoring and collision warning.

[View Repository](https://github.com/HeleenaRobert/social-distancing-monitor)

---

### 🔹 Deforestation Analysis

HSV color segmentation applied to satellite/aerial imagery for vegetation coverage estimation across multiple time periods.

Spatial analysis at scene level - coverage percentage, pixel distribution, and change detection across images.

[View Repository](https://github.com/HeleenaRobert/deforestation-analysis)

---

## 🔄 Tracking Systems

### 🔹 Object Tracking System

Seven OpenCV trackers (CSRT, KCF, MOSSE, MIL, BOOSTING, MEDIANFLOW, TLD) implemented as independent modules plus a side-by-side multi-tracker comparison runner with FPS overlays and documented performance analysis.

[View Repository](https://github.com/HeleenaRobert/object-tracking-opencv)

---

## 🧠 Motion & Pose Analysis Systems

### 🔹 Human Pose Estimation

33-point landmark detection using MediaPipe Pose with coordinate output and skeletal visualization.

Landmark coordinate extraction is the direct equivalent of sparse feature extraction in a localization pipeline.

[View Repository](https://github.com/HeleenaRobert/human-pose-estimation)

---

### 🔹 Golf Swing Analysis

Tracks ear, hip, and wrist landmarks across video frames. Computes swing angle relative to a defined X/Y spatial reference frame - temporal pose tracking with angular state estimation over time.

[View Repository](https://github.com/HeleenaRobert/golf-swing-analysis)

---

### 🔹 Ice Skating Analysis

Four analysis modes: single-leg, dual-leg, full-body, and Pro HUD with live angle graph overlay and full angle history export.

Multi-joint temporal state estimation - structurally analogous to vehicle state estimation in AV systems.

[View Repository](https://github.com/HeleenaRobert/ice-skating-analysis)

---

## 🖼️ Perception Enhancement

### 🔹 Super Resolution Showcase

Benchmarks EDSR, ESPCN, FSRCNN, and LapSRN at 4× upscaling using OpenCV DNN - visual quality and runtime comparison across models.

Directly relevant to perception pipeline quality: super-resolution as a preprocessing step improves detection accuracy on low-resolution camera feeds.

[View Repository](https://github.com/HeleenaRobert/super-resolution-showcase)

---

### 🔹 Super Resolution Toolkit

CLI and Streamlit interface for image upscaling using the same four SR models. Practical tool built on the same inference pipeline.

[View Repository](https://github.com/HeleenaRobert/super-resolution-toolkit)

---

## ⚡ Decision & Event Systems

### 🔹 Intrusion Detection System

Motion-based detection using KNN background subtraction, erosion, and contour filtering - alert generation with bounding box overlays and diagnostic quad-view output.

[View Repository](https://github.com/HeleenaRobert/intrusion-detection-opencv)

---

### 🔹 Blink Detection System

Eye Aspect Ratio (EAR)-based blink detection using state transition logic and real-time EAR visualization. Minimal FSM - two states, one threshold, one transition condition per direction.

[View Repository](https://github.com/HeleenaRobert/blink-detector)

---

### 🔹 Autonomous Kart Safety & Monitoring System

Multi-sensor fusion (GPS, GSM, ultrasonic, thermal) on a live racing vehicle. FSM-based fault detection, redundant power architecture, iterative hardware debugging.

Won 2nd Place - National Electric Kart Championship 2018 (Innovation category), Pune.

[View Repository](https://github.com/HeleenaRobert/ekart-intelligent-safety-system)

---

### 🔹 Smart Bike Safety System

Multi-node 434MHz RF safety architecture across two independent microcontrollers. Prototype to road-tested production across 12 months. Ignition gated on simultaneous multi-condition sensor inputs.

Won 1st Place - Ideathon-Hackathon Talent Trap 2017-2018.  
Published: IJRASET, Feb 2019.

[View Repository](https://github.com/HeleenaRobert/smart-bike-safety-system)

---

### 🔹 Two-Wheeler Accident Alert

GPS-free GSM triangulation, dual-protocol embedded design (I2C + SPI), and temporal false-positive suppression for crash detection.

Published: IOSR-JECE, Nov 2017.

[View Repository](https://github.com/HeleenaRobert/gsm-triangulation-accident-alert)

---

## 💡 Final Note

Each repository is an independent implementation of a specific perception capability.

This system-level repository connects them to demonstrate:

> **How individual perception components integrate into a complete, modular pipeline - and how that pipeline connects to the architecture of real autonomous systems.**

---

## 👤 Author

**Heleena Robert**  
[GitHub](https://github.com/HeleenaRobert)
