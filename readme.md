Best Parameters till now:{'C': 10, 'gamma': 0.1, 'kernel': 'rbf'}

# VoltBrain V1

**Real-time Single Appliance Identification using Current Signal**

### Goal

Detect **which appliance is currently ON** from a current waveform when exactly **one appliance is active at a time**.

Supported appliances:

```python
V1_APPLIANCES = [
    "Charger",
    "Fan",
    "HairDryer",
    "Kettle",
    "LEDLight",
    "LightBulb",
    "Mixer",
    "PowerSupply"
]
```

---

## Scope

### Supported

✅ One appliance ON at a time

✅ Real-time current stream

✅ 350 ms window

✅ Feature extraction

✅ SVM classification

✅ State tracking

✅ Dashboard/API

---

### Not Supported

❌ Multiple appliances simultaneously

❌ Aggregate household NILM

❌ Unknown appliances

❌ Appliance power estimation

❌ Anomaly detection

---

# Architecture

```text
Current Sensor

↓

Current Stream

↓

Circular Buffer (350 ms)

↓

Feature Extractor

    RMS
    Peak
    Variance
    Crest Factor

    THD
    H1,H3,H5,H7,H9

    Wavelet Energies
    Wavelet Entropies

↓

StandardScaler

↓

SVM Classifier

↓

State Tracker

↓

API / Dashboard

↓

Prediction

"Fan"

Confidence: 98%
```

---

# Why this is still a strong project

Many people think:

```text
Single Appliance Detection

↓

Simple Project
```

Actually:

```text
Real Time Streaming

+

Signal Processing

+

FFT

+

Wavelets

+

Feature Engineering

+

ML Pipeline

+

Model Persistence

+

Backend APIs

+

State Machines

+

Dashboard
```

is already a substantial engineering project.

---

# Future Versions

### V1 (Current)

```text
One Appliance ON

↓

Identify Appliance
```

Example:

```text
Current waveform

↓

Prediction

Kettle

Confidence 97%
```

---

### V2

```text
Aggregate Current

↓

Transient Detection

↓

Event Segmentation

↓

Appliance Classification
```

Example:

```text
Fan ON

↓

Kettle ON

↓

Fan OFF

↓

Track events
```

---

### V3

```text
Whole Household NILM

↓

Multiple appliances ON

↓

Disaggregate power

↓

Usage analytics

↓

Anomaly detection
```

# Limitations

Unsupported appliances with electrical characteristics similar to supported appliances may be classified as the nearest supported appliance.

- If we want to use power features which are not much relevant right now. We will need to get the scaling factor of the kits for each sample.

## References
[HugginFace](https://huggingface.co/datasets/maduschek/WHITED)