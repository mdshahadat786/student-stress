import streamlit as st
import pickle
import joblib
import numpy as np

# model load
model = pickle.load(open("model.pkl","rb"))

st.title("Student Stress Detection")

study = st.number_input("Study Hours")
sleep = st.number_input("Sleep Hours")
social = st.number_input("Social Media Hours")
exam = st.number_input("Exam Pressure")
diet = st.number_input("Diet Quality")
physical = st.number_input("Physical Activity")
satisfaction = st.number_input("Study Satisfaction")

if st.button("Predict Stress"):

    data = np.array([[study, sleep, social, exam, diet, physical, satisfaction]])

    prediction = model.predict(data)

    if prediction[0] == 1:

        st.error("High Stress Detected")

        st.subheader("Suggestions to Reduce Stress")

        st.write("• Take proper sleep (7-8 hours)")
        st.write("• Reduce social media usage")
        st.write("• Do daily exercise or walking")
        st.write("• Take short breaks while studying")
        st.write("• Practice meditation or yoga")

    else:

        st.success("Low Stress Level")

        st.subheader("Good Habits")

        st.write("• Maintain your healthy routine")
        st.write("• Continue regular study schedule")
        st.write("• Keep balance between study and rest")