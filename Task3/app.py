import streamlit as st
import cv2
from deepface import DeepFace
import pandas as pd
from datetime import datetime
import os
import shutil
from PIL import Image

# --- Streamlit Config ---
st.set_page_config(page_title="🎢 Horror Roller Coaster Detector", layout="wide")

# --- Custom Dark Theme CSS ---
st.markdown("""
    <style>
    body {
        background-color: #0f1117;
        color: white;
    }
    .main {
        background-color: #0f1117;
        color: white;
    }
    h1, h5 {
        text-align: center;
        color: white;
    }
    .gradient-text {
        background: linear-gradient(90deg, #f63366, #833ab4);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 2.8em;
        font-weight: bold;
        text-align: center;
    }
    .stButton>button {
        background-color: #f63366;
        color: white;
        border-radius: 8px;
        padding: 0.5em 1em;
    }
    .stMarkdown h5 {
        color: #dcdcdc;
    }
    </style>
""", unsafe_allow_html=True)

# --- Header Section ---
st.markdown("<div class='gradient-text'>🎢 Horror Roller Coaster Entry Detector 🎭</div>", unsafe_allow_html=True)
st.markdown("<h5>🚨 Entry not allowed if Age &lt; 13 or Age &gt; 60</h5>", unsafe_allow_html=True)
st.markdown("---")

# --- Clean Previous Frames ---
frames_dir = "frames"
if os.path.exists(frames_dir):
    shutil.rmtree(frames_dir)
os.makedirs(frames_dir, exist_ok=True)

# --- Prepare Output CSV ---
csv_path = "output_data.csv"
df = pd.DataFrame(columns=["Age", "Gender", "Timestamp"])
df.to_csv(csv_path, index=False)

# --- Webcam Capture ---
cap = cv2.VideoCapture(0)
frame_count = 0
detected_genders = []

with st.spinner("📸 Capturing 10 frames..."):
    while frame_count < 10:
        ret, frame = cap.read()
        if not ret:
            st.error("❌ Unable to access webcam.")
            break

        try:
            results = DeepFace.analyze(frame, actions=['age', 'gender'], enforce_detection=False)

            if isinstance(results, list):
                for res in results:
                    age = int(res['age'])
                    gender_raw = res['gender']
                    gender = "Female" if isinstance(gender_raw, dict) and gender_raw.get('Woman', 0) > 0.5 else "Male"

                    detected_genders.append(gender)
                    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

                    region = res.get('region', {})
                    x = region.get('x', 0)
                    y = region.get('y', 0)
                    w = region.get('w', 0)
                    h = region.get('h', 0)

                    label = f"{gender}, Age: {age}"
                    color = (0, 255, 0)
                    if age < 13 or age > 60:
                        label += " ❌ Not Allowed"
                        color = (0, 0, 255)

                    if w > 0 and h > 0:
                        cv2.rectangle(frame, (x, y), (x + w, y + h), color, 2)
                        cv2.putText(frame, label, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)

                    with open(csv_path, "a") as f:
                        f.write(f"{age},{gender},{timestamp}\n")

            save_path = os.path.join(frames_dir, f"frame_{frame_count}.jpg")
            cv2.imwrite(save_path, frame)
            frame_count += 1

        except Exception as e:
            st.warning(f"⚠️ Error analyzing frame: {e}")
            continue

cap.release()
st.success("✅ 10 frames captured successfully.")
st.markdown("---")

# --- Final Gender Output ---
if detected_genders:
    final_gender = detected_genders[-1]
    if final_gender == "Female":
        st.success("👩 Final Detected Gender: **Female**")
    else:
        st.info("👨 Final Detected Gender: **Male**")
else:
    st.error("❌ Could not detect gender.")

# --- Display Frames in 2x5 Grid ---
st.markdown("### 🖼️ Captured Frames")

all_images = sorted(os.listdir(frames_dir))
first_row = st.columns(5)
second_row = st.columns(5)

for i, img_file in enumerate(all_images):
    img_path = os.path.join(frames_dir, img_file)
    image = Image.open(img_path)
    if i < 5:
        first_row[i].image(image, caption=f"Frame {i+1}", use_column_width=True)
    else:
        second_row[i - 5].image(image, caption=f"Frame {i+1}", use_column_width=True)

st.markdown(
    "<div style='text-align: center; color: #cccccc; font-size: 0.9em;'>"
    "🎯 Created by Ashish Thakur | Powered by <b>DeepFace</b> & <b>Streamlit</b>"
    "</div>",
    unsafe_allow_html=True
)
