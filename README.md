# 🩺 AI Maternal & Cardiovascular Clinical Risk Triage

**Author:** Jessica Oboh-Kalu | **Domain:** Biomedical Engineering & Medical AI  
**Target Alignment:** Primary Healthcare Clinical Decision Support & U-Healthcare Monitoring

### 1. Clinical Motivation
Inspired by 22 months of frontline maternal outreach and patient triage observation at **Eredo Primary Health Care (Lagos, Nigeria)**, this project explores how lightweight machine learning can assist busy nurses in flagging high-risk maternal and hypertensive cases early using standard vital signs.

### 2. Dataset & Methodology
- **Input Vital Signs (6 Features):** Age, Systolic Blood Pressure (`SystolicBP`), Diastolic Blood Pressure (`DiastolicBP`), Blood Glucose (`BS`), Body Temperature (`BodyTemp`), and Heart Rate (`HeartRate`).
- **Clinical Safety Metric:** Evaluated primarily on **High-Risk Recall (Sensitivity)** alongside overall accuracy to minimize dangerous false negatives in point-of-care screening.
- **Tech Stack:** Python (`Pandas`, `NumPy`, `Scikit-Learn`, `Matplotlib`, `Seaborn`).

### 3. Project Milestones
- [x] Repository & Clinical Triage Architecture Defined
- [ ] Model Training & Sensitivity Evaluation in Google Colab
- [ ] Confusion Matrix & Vital-Sign Importance Visualization
- [ ] Technical Working Paper & Official DOI Publication (Zenodo)
