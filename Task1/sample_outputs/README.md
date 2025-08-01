# 🧠 Task 1: Age and Gender Prediction using UTKFace Dataset

## 📌 Objective
The goal of Task 1 is to build a machine learning model that predicts the **age** and **gender** of individuals from facial images using the **UTKFace** dataset.

---

## 📂 Project Structure

```
Task1/
│
├── dataset/
│   └── UTKFace/                     # Contains all facial images from the UTKFace dataset
│
├── frame_outputs/                  # Stores generated output images during inference
│
├── model/                          # Folder to store the trained model (.h5)
│
├── AgeGender_Training.ipynb        # Jupyter Notebook for training and evaluation
├── requirements.txt                # Required dependencies
└── README.md                       # Project documentation
```

---

## ⚙️ Requirements

Install the dependencies using:

```bash
pip install -r requirements.txt
```

---

## 📊 Dataset
We used the [UTKFace Dataset](https://susanqq.github.io/UTKFace/) which contains facial images labeled with age, gender, and ethnicity.

- Filename format: `[age]_[gender]_[race]_[date&time].jpg`
- Example: `25_1_2_20170116174525125.jpg`

---

## 🧠 Model Architecture

We used a **custom CNN model** built using TensorFlow/Keras with the following layers:

- Conv2D layers with ReLU activation
- MaxPooling2D layers
- Dropout for regularization
- Dense layers for age and gender outputs

The model was trained to minimize **MAE (Mean Absolute Error)** for age and **binary cross-entropy** for gender.

---

## 📈 Training

The model was trained using the UTKFace dataset with pre-processing that includes:

- Image resizing (to 100x100)
- Normalization
- Label encoding for gender (0: Male, 1: Female)

---

## 🖼️ Output Samples

Predicted age and gender are displayed over the image, and results are saved in the `frame_outputs/` directory.

---

## 💡 Key Features

- 📦 Uses UTKFace dataset for real-world face data
- 🎯 Predicts both **Age** and **Gender**
- 🧠 Built with **Keras** and **TensorFlow**
- 💾 Trained model saved in `.h5` format for future use

---

## 🏁 How to Run

1. Clone this repository
2. Place the UTKFace images in the `dataset/UTKFace/` folder.
3. Open and run `AgeGender_Training.ipynb` for training and evaluation.
4. Model will be saved in `model/` folder and output predictions in `frame_outputs/`.

---

## 📢 Credits

Created by **Ashish Thakur** as part of the **NullClass Internship**.

> 🔁 Deep learning techniques inspired by existing research in age and gender estimation.