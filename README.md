# PCBVision – Machine Learning Module

## Overview

PCBVISION is an AI-based Automated Optical Inspection (AOI) system designed to detect electronic components and defects in Printed Circuit Boards (PCBs).

The machine learning module uses YOLO11s for object detection and supports the identification of electronic components and PCB defects.

## Features

- YOLO11s-based object detection.
- Detection of electronic components and PCB defects.
- Bounding-box localisation and confidence scores.
- OCR integration for extracting visible component markings.
- Reference-based verification through X-MCCV.
- Explainable AI visualisations.
- Model evaluation and performance analysis.

## PCB Defects Detected

The model is trained to detect the following PCB defects:

1. Missing Pad
2. Mouse Bite
3. Open Circuit
4. Short Circuit
5. Spur
6. Spurious Copper

## Dataset

| Parameter | Details |
|---|---|
| Total Images | 8,820 |
| Number of Classes | 89 |
| Training Epochs | 100 |
| Test Images | 882 |
| Ground-truth Instances | 9,345 |
| Input Image Size | 640 × 640 |

The dataset includes electronic components, development boards, ICs, microcontrollers and PCB defects.

Dataset files are not included in this repository.

## Model Performance

The YOLO11s model achieved the following results on the test dataset:

| Metric | Performance |
|---|---:|
| Precision | 89.46% |
| Recall | 78.96% |
| mAP@50 | 85.75% |
| mAP@50–95 | 66.21% |

## Technology Stack

- Python
- YOLO11s
- PyTorch
- OpenCV
- NumPy
- Pandas
- Matplotlib
- Scikit-learn

## Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project

```bash
cd PCBVISION-ML
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

## Project Structure

```text
PCBVISION-ML/
├── src/
├── config/
├── results/
├── notebooks/
├── weights/
├── requirements.txt
├── README.md
└── .gitignore
```

## Model Training

The model was trained using YOLO11s with pretrained weights for 100 epochs.

Training configuration and scripts are provided in the repository.

## Future Improvements

- Improve detection of small PCB defects.
- Increase recall for missing-pad and mouse-bite defects.
- Optimise inference for Raspberry Pi deployment.
- Explore lightweight object detection architectures.
- Improve model robustness under different lighting conditions.

## Project

**PCBVISION – Embedded Explainable AI-Based Automated Optical Inspection System for Printed Circuit Boards.**