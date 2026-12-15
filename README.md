# 🔬 AI-Based Microplastic Detection in Water

---

##  Overview

Microplastic pollution is a growing environmental concern. Microplastics are tiny plastic particles, generally smaller than 5 mm, that can be found in rivers, lakes, oceans, drinking water, and other aquatic environments.

Traditional microplastic detection methods often depend on manual microscopic inspection and expensive laboratory techniques. These approaches can be time-consuming, costly, and dependent on expert analysis.

This project presents an **AI-Based Microplastic Detection System** that uses **deep learning and computer vision** to automatically analyse microscopic water sample images and detect microplastic particles.

The system provides a user-friendly **Streamlit web application** where users can upload water sample images, perform AI-based detection, visualize the results, and view a detection summary.

The project aims to make microplastic detection faster, more accessible, automated, and less dependent on manual inspection.

---

##  Objectives

The main objectives of this project are:

- Detect microplastic particles automatically from water sample images.
- Reduce manual effort involved in microscopic inspection.
- Use deep learning for fast and consistent image analysis.
- Provide a simple and user-friendly web interface.
- Detect and count microplastic particles.
- Display confidence scores for detected particles.
- Generate useful detection summaries and reports.
- Support environmental monitoring and pollution analysis.
- Provide a low-cost and scalable approach for microplastic detection.

---

##  Key Features

###  User Registration and Login

Users can register and log in to access the application.

###  Image Upload

Users can upload microscopic water sample images for analysis.

###  AI-Based Detection

The trained **YOLOv8 deep learning model** detects potential microplastic particles in uploaded images.

###  Bounding Box Detection

Detected particles are highlighted using bounding boxes.

###  Particle Counting

The system automatically counts detected microplastic particles.

###  Confidence Scores

The model provides confidence/probability scores for detected particles.

### Detection Summary

The application provides information such as:

- Total detected particles
- Particle size information
- Detection coordinates
- Confidence values
- Detection table

###  Automated Reporting

Detection results can be summarized into reports for documentation and analysis.

###  Streamlit Web Application

The system provides a simple web interface so users can perform AI-based detection without directly interacting with the machine learning model.

---

##  System Workflow

```text
                  ┌───────────────────────┐
                  │   Water Sample Image  │
                  └───────────┬───────────┘
                              │
                              ▼
                  ┌───────────────────────┐
                  │  Image Preprocessing  │
                  │                       │
                  │ • Resize              │
                  │ • Normalize           │
                  │ • Noise Reduction     │
                  │ • Enhancement         │
                  └───────────┬───────────┘
                              │
                              ▼
                  ┌───────────────────────┐
                  │      YOLOv8 Model     │
                  │     AI Detection      │
                  └───────────┬───────────┘
                              │
                              ▼
                  ┌───────────────────────┐
                  │ Microplastic          │
                  │ Detection             │
                  └───────────┬───────────┘
                              │
             ┌────────────────┼────────────────┐
             │                │                │
             ▼                ▼                ▼
       Bounding Boxes    Particle Count   Confidence
             │                │                │
             └────────────────┼────────────────┘
                              │
                              ▼
                  ┌───────────────────────┐
                  │   Detection Summary   │
                  │   & Visualization     │
                  └───────────┬───────────┘
                              │
                              ▼
                  ┌───────────────────────┐
                  │       Report          │
                  └───────────────────────┘
```
---

## 🛠️ Technology Stack

| Category | Technology |
|----------|------------|
| Programming Language | Python |
| Deep Learning | YOLOv8 |
| Computer Vision | OpenCV |
| Image Processing | Pillow (PIL) |
| Web Application | Streamlit |
| Model Training | Google Colab |
| Dataset / Storage | Kaggle / Google Drive |
| Annotation | Roboflow / LabelImg |

---

## 🔬 Methodology

The proposed system follows a structured pipeline for detecting microplastics from water sample images.

### 1. Data Collection

Water sample images or microscopic images containing microplastic and non-microplastic particles are collected from open-source datasets and laboratory observations.

### 2. Data Preprocessing

The collected images are prepared for model training and inference.

Preprocessing includes:

- Noise removal
- Blur and unwanted artifact removal
- Image resizing
- Image normalization
- Contrast enhancement
- Data augmentation

Data augmentation can include:

- Rotation
- Flipping
- Contrast adjustment

### 3. Feature Extraction

Important visual characteristics are considered, including:

- Particle shape
- Particle size
- Edges
- Texture
- Colour

### 4. Image Annotation

Microplastic particles are labelled using annotation tools such as:

- Roboflow
- LabelImg

### 5. Model Training

The labelled dataset is used to train the deep learning model.

The project uses **YOLOv8** for object detection.

Model training can be performed using GPU resources such as **Google Colab**.

### 6. Model Evaluation

The model can be evaluated using:

- Accuracy
- Precision
- Recall
- mAP
- F1-score
- Confusion Matrix

### 7. AI Detection

After training, the model receives a new water sample image and identifies potential microplastic particles.

### 8. Result Visualization

The application displays:

- Detected particles
- Bounding boxes
- Confidence scores
- Particle count
- Detection information

### 9. Report Generation

The system generates a detection summary containing the analysis results and particle information.

---

##  YOLOv8 Model

The project uses **YOLOv8 (You Only Look Once)** as the deep learning object detection model.

YOLOv8 is used to:

- Detect microplastic particles
- Locate particles using bounding boxes
- Estimate detection confidence
- Count detected particles
- Perform fast image-based detection

---

## 📊 Results

The project presentation reports that the developed YOLOv8-based system achieved **98% accurate identification of microplastics**.

The reported results also indicate that automated image detection reduces manual effort and errors, while the Streamlit web application provides user-friendly, real-time results.

### Reported Result

| Metric | Result |
|--------|--------|
| Model | YOLOv8 |
| Application | Streamlit |
| Detection Target | Microplastic Particles |
| Reported Identification Accuracy | 98% |

> **Note:** The 98% value is the result reported in the project presentation.

---

##  Application Features

###  Register / Login

Provides user registration and login functionality.

###  Home

Provides an overview of the application and navigation to the main detection features.

###  About Microplastics

Provides information about:

- Microplastics
- Sources of microplastics
- Environmental impact
- Health concerns

###  Upload

Allows users to upload water sample images for AI-based detection.

###  Detection Summary

Displays detection results including:

- Total microplastics
- Particle information
- Particle size
- Detection coordinates
- Detection table

---

## ⚙️ System Requirements

### Hardware Requirements

#### Minimum

| Component | Minimum Specification |
|-----------|-----------------------|
| Processor | Intel Core i3, 2.0 GHz or higher |
| RAM | 8 GB |
| Storage | 250 GB HDD |
| Graphics | Integrated graphics |
| Imaging Device | Basic smartphone camera / USB microscope |

#### Recommended

| Component | Recommended Specification |
|-----------|---------------------------|
| Processor | Intel Core i5/i7 or AMD Ryzen 5+ |
| RAM | 16 GB or more |
| Storage | 256 GB SSD or higher |
| Graphics | NVIDIA GPU 4 GB+ |
| Imaging Device | High-resolution digital microscope |

---

##  Software Requirements

- Windows 10/11 64-bit
- Python 3.8 – 3.12
- Ultralytics YOLOv8
- OpenCV
- Pillow
- Streamlit
- Google Colab
- Google Drive
- Kaggle

---


