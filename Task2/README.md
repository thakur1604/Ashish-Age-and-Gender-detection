# 📁 Task 2 – Senior Citizen Identification using Real-Time Age & Gender Detection

### 👨‍💼 Project by: Ashish Thakur  
### 📅 Internship: NullClass – Machine Learning Internship  
### 📌 Task: Real-Time Age & Gender Detection for Identifying Senior Citizens  
### 🧠 Model: Age-Gender Detection Model from NullClass Age-Gender Detection Project

---

## 📝 Project Description

This project focuses on real-time identification of senior citizens using webcam input. The goal is to detect individuals who are **above 60 years old**, using **live video feed** and a **pre-trained age-gender detection model**. Each detected person's **age**, **gender**, and **timestamp** are saved into a CSV file for logging and review purposes.

---

## 🎯 Objectives

- Real-time webcam capture using OpenCV.
- Face detection and age/gender classification using Deep Learning (Keras-based model).
- Highlight senior citizens (age > 60) in **red rectangles**.
- Save frames with overlays to `frame_outputs/` directory.
- Save detection data to `output_data.csv`.

---

## 💡 Features

- ✅ Real-time age & gender detection from webcam.
- ✅ Uses custom `.hdf5` model for better accuracy (from NullClass Project).
- ✅ Highlights senior citizens with RED bounding boxes.
- ✅ Saves detection metadata in CSV format.
- ✅ Saves detection images with labels.
- ❌ GUI not used in this task (optional).

---

## 🧠 Model Info

- Framework: **Keras + TensorFlow**
- Model: **Pre-trained Age-Gender Estimation (`model.hdf5`)**
- Input: Live video frames from webcam
- Output: Age (int), Gender (Male/Female)

---

## 📂 Project Structure

Task2_SeniorCitizen_RealTime/
│
├── model.hdf5 # Pre-trained age-gender detection model
├── output_data.csv # Stores detected age, gender, and timestamp
├── frame_outputs/ # Saved frames with bounding boxes
│ ├── frame_0.jpg
│ ├── frame_1.jpg
│ └── ...
├── main.py # Main script for webcam detection
├── README.md # Project documentation (this file)
└── requirements.txt # All dependencies


---

## 📦 Requirements

Install all dependencies using:

```bash
pip install -r requirements.txt



