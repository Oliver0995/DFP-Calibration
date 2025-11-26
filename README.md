# DFP-Calibration

Single-view **digital fringe projection (DFP)** camera–projector calibration in Python.

This project implements an end-to-end calibration pipeline for a **camera–projector system** using
multi-frequency phase-shifting fringe projection and Zhang’s method. The goal is to obtain a
pixel-to-pixel correspondence between the camera and projector so that images captured by the camera
can be mapped into the projector coordinate system as if they were “taken by the projector”.

---

## Features

- 🔦 **Sinusoidal fringe generation**  
  - Multi-frequency, phase-shifting sinusoidal patterns  
  - Horizontal and vertical fringe sets  
  - Multiple phase shifts per frequency

- 📷 **Image acquisition workflow**  
  - Captures intensity images of each projected fringe pattern  
  - Captures white-field images at multiple target positions for camera calibration

- 🧠 **Phase processing**  
  - Computes wrapped phase maps from captured fringe sequences  
  - Multi-frequency phase unwrapping to obtain absolute phase maps  
  - Separate processing for test (camera) and reference (projector) fringes

- 🎯 **Camera–projector calibration**  
  - Camera calibration using Zhang’s method (OpenCV) from white-field images  
  - Projector calibration using absolute phase maps and pixel-to-pixel correspondence  
  - Final mapping that allows any camera image to be re-projected in projector coordinates

- 🧰 **Modular toolbox**  
  - Utility functions for:
    - Pattern generation
    - Phase calculation and unwrapping
    - Calibration, reprojection, and error evaluation

---

## Project Structure

```text
DFP-Calibration/
├─ Main_calibration.py   # Main script: runs the full calibration workflow
├─ Measure.py            # Measurement / evaluation routines (e.g. tests, error analysis)
├─ test.py               # Small tests / experiments / quick checks
└─ TOOLBOX/              # Helper modules (pattern generation, phase processing, utilities, etc.)
