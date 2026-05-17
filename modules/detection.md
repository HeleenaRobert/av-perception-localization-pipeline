# 🎯 Detection Module

## 📌 Overview

The detection module identifies objects and entities within a scene - converting raw visual input into structured data that every downstream module depends on.

Detection answers the fundamental question:

> **"What is present in the environment?"**

It is the entry point of the perception pipeline. Everything downstream - spatial reasoning, tracking, decision systems - is only as good as what detection provides.

---

## 🧠 Role in the System

Within the perception pipeline:

Input → [Detection] → Spatial Reasoning → Tracking → Interpretation → Decision

The output of this stage feeds all subsequent modules.

---

## 🧩 Core Outputs

Detection produces:

- Bounding boxes (x, y, width, height)
- Class labels
- Confidence scores

These outputs provide the foundation for spatial reasoning, tracking, and decision logic downstream.

---

## ⚙️ Techniques Used

### 1. OpenCV DNN-Based Inference

All detection implementations use OpenCV's DNN module - running pretrained models directly without requiring full deep learning frameworks at inference time.

```python
net = cv2.dnn.readNetFromCaffe("deploy.prototxt", "model.caffemodel")
blob = cv2.dnn.blobFromImage(image, 0.007843, (300, 300), 127.5)
net.setInput(blob)
detections = net.forward()
```

The preprocessing values are model-specific:

- `0.007843` = 1/127.5 - scales pixel values to [-1, 1]
- `127.5` mean subtraction - centers the input distribution
- `(300, 300)` - MobileNet-SSD's fixed input resolution

These are not arbitrary numbers - they are the exact preprocessing parameters the model was trained with. Using wrong values silently degrades detection quality without throwing an error.

---

### 2. Model Selection Under Constraints

**The crop disease detection system** required a model deployable on a Raspberry Pi with 1GB RAM for real-time field inference. The selection process:

- YOLOv4 evaluated - ruled out, memory footprint too large
- YOLOv5s evaluated - borderline, inference too slow on CPU
- MobileNet-SSD selected - lightweight, fast, sufficient accuracy for leaf disease classification

Model choice is not about which model scores highest on COCO benchmarks. It is about which model works within the deployment constraints of the actual hardware.

---

### 3. Multi-Model Benchmarking

Rather than assuming one model fits all tasks, four models were benchmarked side by side:

| Model | Speed | Accuracy | Size | Best For |
| --- | --- | --- | --- | --- |
| YOLOv5s (ONNX) | Fast | High | ~28MB | General use |
| YOLOv4 | Moderate | High | ~245MB | High precision |
| YOLOv4-Tiny | Very fast | Moderate | ~23MB | Edge / real-time |
| MobileNet-SSD | Fast | Moderate | ~67MB | Low-resource |

This benchmarking discipline - evaluate before committing - is the same approach used in AV perception stack development where model selection decisions have downstream consequences across the entire system.

---

## ⚖️ Engineering Considerations

### 🔹 Preprocessing Matters

Wrong preprocessing = silently broken detection. The blob parameters must match the training distribution exactly. This is a common source of bugs when deploying pretrained models - the model loads fine, runs fine, and produces garbage outputs with no error message.

---

### 🔹 Confidence Threshold Tuning

```python
if confidence > 0.5:
    # draw bounding box
```

The threshold is a tunable parameter - not a fixed truth. Lower threshold → more detections, more false positives. Higher threshold → fewer detections, more missed objects.

The right value depends on the application:

- Safety systems → lower threshold, catch more, filter downstream
- Precision tasks → higher threshold, only act on high confidence

---

### 🔹 Detection is a Bottleneck

Detection is typically the most compute-intensive stage in the pipeline. Everything downstream runs faster - tracking, spatial reasoning, decision logic are all lightweight compared to a forward pass through a deep network.

Optimizing detection latency has the highest leverage on overall pipeline throughput.

---

### 🔹 Deployment Context Determines Model Choice

- Edge (Raspberry Pi, embedded) → MobileNet-SSD, YOLOv4-Tiny
- Desktop / GPU → YOLOv4, YOLOv5
- ONNX format → framework-agnostic, OpenCV DNN compatible

---

## 🧪 Implementations

---

### 🔗 Object Detection Model Comparison

Benchmarks YOLOv4, YOLOv5s, YOLOv4-Tiny, and MobileNet-SSD on the same input image using OpenCV DNN - side-by-side accuracy, speed, and model size comparison.

This is the benchmarking discipline applied before model selection in any real deployment.

[View Repository](https://github.com/HeleenaRobert/object-detection-comparison)

---

### 🔗 MobileNet-SSD Object Detection

Lightweight detection pipeline using OpenCV DNN. The same model and preprocessing pipeline used in the field-deployed crop disease detection system.

[View Repository](https://github.com/HeleenaRobert/mobilenet-ssd-object-detection)

---

### 🔗 Face Detection using OpenCV DNN

ResNet SSD-based face detector with modular utility functions. Demonstrates the same DNN inference pattern applied to a specialized detection task.

[View Repository](https://github.com/HeleenaRobert/face-detection-dnn)

---

### 🔗 OpenCV DNN Image Classifier

DenseNet-121 classification via OpenCV DNN with both CLI batch mode and Streamlit web interface. Demonstrates the same inference pipeline extended to classification rather than detection.

[View Repository](https://github.com/HeleenaRobert/opencv-dnn-image-classifier)

---

## 🧩 System Integration

Detection outputs feed every downstream module:

- **Detection → Spatial Reasoning**
  Bounding boxes become spatial references for distance computation and scene structure extraction

- **Detection → Tracking**
  Initial detections seed tracker initialization - tracking maintains identity, detection provides ground truth

- **Detection → Decision Systems**
  High-confidence detections trigger threshold checks and event logic downstream

---

## ⚠️ Limitations

- Sensitive to lighting variation and occlusion
- Preprocessing parameters must match training distribution exactly
- High compute cost - primary pipeline bottleneck
- Pretrained models may not generalize to novel environments without fine-tuning

---

## 💡 Key Insight

> **Detection is not the goal - it is the foundation. The engineering discipline is not picking the most accurate model. It is picking the right model for the constraints, preprocessing it correctly, and understanding exactly what it will and will not detect in your deployment environment.**

---

## 👤 Author

**Heleena Robert**  
[GitHub](https://github.com/HeleenaRobert)
