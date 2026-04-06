import streamlit as st
import numpy as np

def sigmoid(z):
    return 1 / (1 + np.exp(-z))

def predict_admission(gre, toefl, university_rating, sop, lor, cgpa, research):
    weights = np.array([0.0035, 0.01, 0.02, 0.12, 0.1, 0.6, 0.3])
    bias = -3.5

    x = np.array([gre, toefl, university_rating, sop, lor, cgpa, research])
    z = np.dot(weights, x) + bias
    prob = sigmoid(z)

    return prob

# UI
st.set_page_config(page_title="Admission Predictor", page_icon="🎓")
st.title("🎓 Graduate Admission Predictor")
st.write("Enter Student Data.")

# Manual Inputs (no dataset option)
gre = st.number_input("GRE Score", 260, 340, 300)
toefl = st.number_input("TOEFL Score", 80, 120, 100)
university_rating = st.number_input("University Rating (1-5)", 1, 5, 3)
sop = st.number_input("SOP Strength (1-5)", 1.0, 5.0, 3.0)
lor = st.number_input("LOR Strength (1-5)", 1.0, 5.0, 3.0)
cgpa = st.number_input("CGPA (out of 10)", 6.0, 10.0, 8.0)
research = st.selectbox("Research Experience", ["No", "Yes"])

research_bin = 1 if research == "Yes" else 0

# Prediction
if st.button("Predict Admission"):
    prob = predict_admission(gre, toefl, university_rating, sop, lor, cgpa, research_bin)
    percentage = prob * 100

    st.subheader("🎯 Result")

    if percentage >= 50:
        st.success(f"✅ Likely ADMITTED\n📈 Probability: {percentage:.2f}%")
    else:
        st.error(f"❌ Likely REJECTED\n📉 Probability: {percentage:.2f}%")