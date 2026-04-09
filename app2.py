import streamlit as st
from text_emotion import detect_text_emotion
from face_emotion import detect_face_emotion
from task_recommender import recommend_task
from stress_alert import check_stress, send_alert
from mood_tracker import log_mood

st.title("🧠 Amdox AI Task Optimizer")

name = st.text_input("Employee Name")

option = st.selectbox("Choose Input Type", 
                      ["Text", "Face"])

emotion = None

# TEXT INPUT
if option == "Text":
    text = st.text_area("Enter your thoughts")

    if st.button("Analyze Emotion"):
        emotion, score = detect_text_emotion(text)
        st.success(f"Emotion: {emotion} ({score:.2f})")

# FACE INPUT
elif option == "Face":
    if st.button("Capture Emotion"):
        emotion, score = detect_face_emotion()
        st.success(f"Emotion: {emotion} ({score:.2f})")

# AFTER DETECTION
if emotion:
    # Recommend task
    tasks = recommend_task(emotion)
    st.subheader("📌 Recommended Tasks")
    for t in tasks:
        st.write("✔", t)

    # Log mood
    log_mood(name, emotion)

    # Stress alert
    if check_stress(emotion):
        send_alert(name, emotion)
        st.error("⚠ Stress Detected! HR Notified")
        
import hashlib     
def anonymize(name):
    return hashlib.sha256(name.encode()).hexdigest()