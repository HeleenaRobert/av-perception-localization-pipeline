# ⚡ Decision & Event Systems Module

## 📌 Overview

The decision and event systems module converts perception outputs into **actions, alerts, or control signals**.

While earlier modules focus on understanding the environment, this module answers:

> **"What should be done based on what we observe?"**

This is where perception becomes consequential - and where the engineering stakes are highest. A false positive in detection is an annotation error. A false positive in a decision system on a moving vehicle is a safety incident.

---

## 🧠 Role in the System

Within the perception pipeline:

Input → Detection → Spatial Reasoning → Tracking → Motion Analysis → [Decision]

This is the final stage, where perception becomes actionable. Every upstream module exists to serve this layer.

---

## 🚗 Real-World Decision Systems - Field Deployed

Before the software implementations, these decision systems ran on real vehicles:

**Kart Safety System - FSM on a Live Racing Vehicle**
The Kart implements a multi-condition Finite State Machine where three independent events each trigger a GSM alert with live GPS coordinates:

- Ignition failure within defined time window
- Sudden mid-track stoppage
- Kill-switch activation

False positive suppression was not optional - a single ultrasonic threshold breach on a rough track surface must not trigger an emergency alert to the pit crew. Multi-condition validation before action.

This is the same design principle behind AV fault detection: confirm before acting, filter noise before escalating.

[View Repository](https://github.com/HeleenaRobert/ekart-intelligent-safety-system)

---

**Smart Bike Safety System - Ignition Gating Logic**
The Smart Bike implements simultaneous multi-condition ignition gating across two independent microcontrollers communicating via 434MHz RF:

- Helmet worn (axis sensor on helmet MCU)
- Rider seated (FSR on bike MCU)
- Side stand retracted (switch on bike MCU)

All three conditions must be TRUE simultaneously before ignition is permitted. Any single failure blocks the start.

This is AND-gate safety logic at the embedded level - the same principle used in AV system arming sequences where multiple sensor confirmations are required before autonomous mode engages.

Published: IJRASET, Feb 2019.  
[View Repository](https://github.com/HeleenaRobert/smart-bike-safety-system)

---

**Two-Wheeler Accident Alert - False Positive Suppression**
The accident alert system implements a deliberate 10-second confirmation window after an X-axis threshold breach before triggering the GSM alert:

- Gyro breach detected → start confirmation timer
- If sustained for 10 seconds → genuine crash → alert
- If resolved within 10 seconds → road vibration → suppress

This temporal validation pattern - detect, confirm, then act - is fundamental to any safety-critical decision system.

Published: IOSR-JECE, Nov 2017.  
[View Repository](https://github.com/HeleenaRobert/gsm-triangulation-accident-alert)

---

## 🧩 Core Capabilities

### 🔹 1. Finite State Machine Logic

Manages system state transitions based on sensor inputs and perception outputs.

- Defined states: normal, alert, recovery, reset
- Transition conditions: threshold breaches, timeouts, multi-sensor confirmations
- Exit conditions: explicit reset or timeout-based recovery

---

### 🔹 2. False Positive Suppression

Prevents spurious triggers from noisy sensor data.

- Temporal confirmation windows
- Multi-condition AND-gate logic
- Threshold tuning per deployment environment

---

### 🔹 3. Alert Generation

Produces outputs that notify or respond to events.

- Visual alerts (bounding boxes, overlays, HMI displays)
- GSM SMS alerts with GPS coordinates
- Buzzer and LED indicators
- Log outputs and counters

---

### 🔹 4. Embedded System Integration

Decision logic integrated directly with hardware:

- Relay control (ignition switching)
- GSM module activation on crash confirmation
- LCD display feedback for rider state
- Power management (GSM off until needed)

---

## ⚙️ Techniques Used

### 1. Threshold-Based Logic

if distance < threshold:  
trigger_alert()

Simple, fast, deterministic. Used in proximity detection, temperature monitoring, and crash detection. The challenge is always threshold tuning - too sensitive triggers false positives, too loose misses real events.

---

### 2. Finite State Machines

State machines make decision logic explicit and auditable. Each state has defined entry conditions, behaviour, and exit transitions. No hidden logic, no implicit state.

The Kart FSM states:

- IDLE → waiting for ignition
- RUNNING → normal operation, monitoring active
- ALERT → event detected, GSM triggered
- RESET → waiting for manual clear

---

### 3. Temporal Validation

Time-based confirmation before action:

breach detected → start_timer(10s)  
if still_breached after 10s → confirm_event()  
else → suppress()

Filters transient noise from genuine events. The timer duration is a tunable parameter - shorter for faster response, longer for fewer false positives.

---

## ⚖️ Engineering Considerations

### 🔹 Precision vs Responsiveness

| Approach | Advantage | Limitation |
| --- | --- | --- |
| Fast triggers | Immediate response | Higher false positives |
| Temporal validation | More reliable | Slight response delay |
| Multi-condition AND | Highest reliability | More complex logic |

For safety-critical systems, reliability beats speed. A delayed alert is recoverable. A false alert on a moving vehicle is not.

---

### 🔹 Power Management in Embedded Systems

The GSM module in the accident alert system is kept powered OFF until a crash is confirmed - programmatically switched on only when needed. This reduces current draw on the 12V vehicle supply significantly.

In AV systems, the same principle applies to high-power compute modules - power gating non-critical components during low-activity periods.

---

### 🔹 Upstream Dependency

Decision systems are only as good as their upstream inputs. Noisy detection → noisy spatial reasoning → noisy tracking→ unreliable decisions. System robustness must be designed at every layer, not just the decision layer.

---

## 🧪 CV-Based Implementations

---

### 🔗 Intrusion Detection System

Background subtraction (KNN) with erosion and contour filtering detects motion in video. When motion exceeds contour area threshold - alert triggered, bounding box overlaid, diagnostic quad-view saved.

The false positive handling here mirrors the embedded systems approach - contour filtering suppresses noise before the alert fires.

[View Repository](https://github.com/HeleenaRobert/intrusion-detection-opencv)

---

### 🔗 Blink Detection System

Eye Aspect Ratio (EAR) drops below threshold → state transitions from OPEN to CLOSED. EAR rises above threshold → state transitions back to OPEN. One complete cycle = one confirmed blink.

This is a minimal FSM implemented in CV - two states, one threshold, one transition condition per direction. The same pattern scales to complex AV state machines.

[View Repository](https://github.com/HeleenaRobert/blink-detector)

---

## 🧩 System Integration

Decision systems depend on all prior modules:

- **Spatial Reasoning → Decision**
  Proximity violations, lane departures, region breaches

- **Tracking → Decision**
  Motion-based event detection, persistence confirmation

- **Motion Analysis → Decision**
  Behavior-based triggers, posture anomalies, movement classification

- **Embedded Sensors → Decision**
  Direct hardware input bypassing CV pipeline entirely - the fastest possible decision path for safety-critical events

---

## ⚠️ Limitations

- Threshold values are environment-dependent - require tuning per deployment
- Upstream errors propagate into decision quality
- No learning-based adaptation in current implementations - thresholds are fixed, not dynamic
- GSM alert latency depends on network availability

---

## 💡 Key Insight

> **A perception system becomes meaningful only when it can act. But acting wrongly on a moving vehicle is worse than not acting at all. The engineering challenge is not building a system that responds - it is building one that responds correctly, reliably, and only when it should.**

---

## 👤 Author

**Heleena Robert**  
[GitHub](https://github.com/HeleenaRobert)
