import numpy as np
import pandas as pd
import streamlit as st
from sklearn.ensemble import RandomForestClassifier

@st.cache_resource
def load_model():
    df = pd.read_csv("maternal_clean.csv")
    features = ["Age", "SystolicBP", "DiastolicBP", "BS", "BodyTemp", "HeartRate"]
    model = RandomForestClassifier(n_estimators=200, random_state=42)
    model.fit(df[features], df["is_high"])
    return model

model = load_model()
thresh = 0.35

st.title("Maternal Triage Queue Prototype")
st.caption("Queue-priority demo only. Never clears a patient to go home.")

age = st.number_input("Age (years)", 10, 70, 28)
sbp = st.number_input("Systolic BP (mmHg)", 60, 220, 120)
dbp = st.number_input("Diastolic BP (mmHg)", 40, 140, 80)
bs = st.number_input("Blood glucose (mmol/L)", 2.0, 30.0, 7.0, step=0.1)
temp_c = st.number_input("Body temperature (°C)", 35.0, 41.0, 37.0, step=0.1)
hr = st.number_input("Heart rate (bpm)", 40, 180, 80)

temp_f = temp_c * 9 / 5 + 32

if st.button("Check queue priority"):
    row = np.array([[age, sbp, dbp, bs, temp_f, hr]])
    prob = float(model.predict_proba(row)[0, 1])

    rules = []
    if sbp >= 140 or dbp >= 90:
        rules.append("BP >= 140/90 mmHg")
    if bs >= 11.1:
        rules.append("Glucose >= 11.1 mmol/L")

    st.metric("Model high-risk score", f"{prob:.2f}")
    if rules or prob >= thresh:
        st.error("Escalate for immediate nurse review")
        if rules:
            st.write("Safety rule triggered:", ", ".join(rules))
        if prob >= thresh:
            st.write(f"Model score >= {thresh:.2f} operating threshold")
    else:
        st.warning("Standard queue — still reassess if symptoms appear")
