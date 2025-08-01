# 🎢 Age & Gender Detection for Horror Roller Coaster

A Streamlit-based real-time webcam app for **age and gender detection** using DeepFace.  
Designed to simulate a **theme park horror ride** where **only people aged 13–60 are allowed**.

> ✅ Built using a custom UI in Streamlit  
> ✅ Displays face frames in a stylish grid  
> ✅ Shows final predicted gender based on DeepFace confidence  
> ✅ Saves results (age, gender, time) to CSV  

---

## 🚀 Features

- 🎥 Real-time webcam face detection
- 🔍 Predicts Age & Gender using DeepFace
- ❌ Flags users under 13 or over 60 as “Not allowed”
- 🧾 Saves output to CSV (Age, Gender, Timestamp)
- 🖼️ Captured frames saved to `frame_outputs/`
- 🧠 Final gender determined by highest confidence
- 🌑 Dark mode UI with stylish layout using Streamlit

---

## 📁 Folder Structure

```
Task3_AgeGender_RollerCoaster/
├── app.py                  # Main Streamlit application
├── requirements.txt        # Required libraries
├── README.md               # Project documentation
├── .gitignore              # To exclude generated files from Git
├── output_data.csv         # CSV output (auto-generated)
├── frame_outputs/          # Folder to store frames
└── .deepface/              # (Optional) Folder for custom DeepFace models
```

---

## 🛠️ Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/Task3_AgeGender_RollerCoaster.git
cd Task3_AgeGender_RollerCoaster
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. (Optional) Add custom DeepFace weights  
If DeepFace doesn’t download models automatically, place them manually:

- Create folder:  
  `C:\Users\<your-user>\.deepface\weights`

- Download from:  
  https://github.com/yu4u/age-gender-estimation/releases

---

## ▶️ Run the App

```bash
streamlit run app.py
```

Then allow camera access.  
The app will:

- Capture 10 face frames
- Display annotated faces in a 2-row grid
- Show final predicted gender
- Save output to `output_data.csv`

---

## 🧠 Acknowledgment

We have used the **DeepFace model** from the  
🎓 **NullClass Age-Gender Detection Project**  
as the base for age and gender estimation logic.

---

## 🎯 Credits

Made with ❤️ by **Ashish Thakur**
Powered by 🤖 **DeepFace** & 🌐 **Streamlit**

<span style="color:lightgray">🎯 Created by Ashish Thakur | Powered by DeepFace & Streamlit</span>