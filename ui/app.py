import streamlit as st
import joblib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
model = joblib.load('models/final_model.pkl')

st.title("💓 Heart Disease Prediction App")

st.markdown("""
Enter your health information below and click **Predict** to see if you're at risk.
""")

age = st.number_input("Age", min_value=0, max_value=120, value=30)
sex = st.selectbox("Choose your Gender: ", ["Male", "Female"])
sex = 1 if sex == 'Male' else 0
cp = st.selectbox("Chest Pain Type", ['Typical Angina', 'Atypical Angina', 'Non-Anginal Pain', 'Asymptomatic'])
cp = {'Typical Angina': 1, 'Atypical Angina': 2, 'Non-Anginal Pain': 3, 'Asymptomatic': 4}[cp]
trestbps = st.number_input("Resting Blood Pressure (mm Hg) On Admission to the hospital", min_value=0, max_value=300, value=120)
chol = st.number_input("Serum Cholesterol (mg/dl)", min_value=0, max_value=600, value=200)
fbs = st.selectbox("Fasting Blood Sugar > 120 mg/dl", ["Yes", "No"])
fbs = 1 if fbs == 'Yes' else 0
restecg = st.selectbox("Resting Electrocardiographic Results", ['Normal', 'ST-T Wave Abnormality', 'Left Ventricular Hypertrophy'])
restecg = {'Normal': 0, 'ST-T Wave Abnormality': 1, 'Left Ventricular Hypertrophy': 2}[restecg]
thalach = st.number_input("Maximum Heart Rate Achieved", min_value=0, max_value=250, value=150)
exang = st.selectbox("Exercise Induced Angina", ["Yes", "No"])
exang = 1 if exang == 'Yes' else 0
oldpeak = st.number_input("ST Depression Induced by Exercise Relative to Rest", min_value=0.0, max_value=10.0, value=1.0)
slope = st.selectbox("Slope of the Peak Exercise ST Segment", ['Upsloping', 'Flat', 'Downsloping'])
slope = {'Upsloping': 1, 'Flat': 2, 'Downsloping': 3}[slope]
ca = st.number_input("Number of Major Vessels (0-3) Colored by Fluoroscopy", min_value=0, max_value=3, value=0)
thal = st.selectbox("Thalassemia", ['Normal', 'Fixed Defect', 'Reversible Defect'])
thal = {'Normal': 3, 'Fixed Defect': 6, 'Reversible Defect': 7}[thal]

input_data = np.array([age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal]).reshape(1, -1)

scaler = joblib.load('models/scaler.pkl')
input_data_scaled = scaler.transform(input_data)

if st.button("Predict"):
    prediction = model.predict(input_data_scaled)
    probabilities = model.predict_proba(input_data_scaled)[0]
    
    # Map predictions to risk levels
    risk_levels = {
        0: "No Heart Disease",
        1: "Mild Heart Disease", 
        2: "Moderate Heart Disease",
        3: "Severe Heart Disease",
        4: "Very Severe Heart Disease"
    }
    
    risk_colors = {
        0: "success",
        1: "warning", 
        2: "error",
        3: "error",
        4: "error"
    }
    
    predicted_risk = prediction[0]
    risk_name = risk_levels.get(predicted_risk, f"Risk Level {predicted_risk}")
    confidence = probabilities[predicted_risk] * 100
    
    # Display prediction with appropriate styling
    if predicted_risk == 0:
        st.success(f"✅ **{risk_name}** (Confidence: {confidence:.1f}%)")
        st.info("Keep up the healthy lifestyle! Continue with regular exercise and a balanced diet.")
    elif predicted_risk == 1:
        st.warning(f"⚠️ **{risk_name}** (Confidence: {confidence:.1f}%)")
        st.info("Consider consulting a healthcare professional for a comprehensive health checkup.")
    else:
        st.error(f"🚨 **{risk_name}** (Confidence: {confidence:.1f}%)")
        st.error("Please consult a healthcare professional immediately for proper evaluation and treatment.")
    
    # Show probability distribution
    st.subheader("Risk Level Probabilities:")
    prob_df = pd.DataFrame({
        'Risk Level': [risk_levels[i] for i in range(len(probabilities))],
        'Probability (%)': [f"{prob*100:.1f}%" for prob in probabilities]
    })
    st.dataframe(prob_df, use_container_width=True)
