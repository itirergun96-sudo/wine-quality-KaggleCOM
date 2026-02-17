# src/app.py

import streamlit as st
import pandas as pd
import joblib

# Load model
model = joblib.load("wine_model.pkl")

st.title("🍷 Wine Quality Predictor")

st.write("Şarabın kimyasal özelliklerini gir, kalite tahmini al.")

# Input form
fixed_acidity = st.number_input("Fixed acidity", 0.0, 20.0, 8.0)
volatile_acidity = st.number_input("Volatile acidity", 0.0, 2.0, 0.5)
citric_acid = st.number_input("Citric acid", 0.0, 1.0, 0.3)
residual_sugar = st.number_input("Residual sugar", 0.0, 20.0, 2.0)
chlorides = st.number_input("Chlorides", 0.0, 1.0, 0.08)
free_sulfur = st.number_input("Free sulfur dioxide", 0.0, 100.0, 15.0)
total_sulfur = st.number_input("Total sulfur dioxide", 0.0, 300.0, 50.0)
density = st.number_input("Density", 0.990, 1.010, 0.996)
ph = st.number_input("pH", 2.5, 4.5, 3.3)
sulphates = st.number_input("Sulphates", 0.0, 2.0, 0.6)
alcohol = st.number_input("Alcohol", 5.0, 20.0, 10.0)

if st.button("Predict Quality"):

    data = pd.DataFrame([{
        "fixed acidity": fixed_acidity,
        "volatile acidity": volatile_acidity,
        "citric acid": citric_acid,
        "residual sugar": residual_sugar,
        "chlorides": chlorides,
        "free sulfur dioxide": free_sulfur,
        "total sulfur dioxide": total_sulfur,
        "density": density,
        "pH": ph,
        "sulphates": sulphates,
        "alcohol": alcohol
    }])

    pred = model.predict(data)[0]
    pred = int(round(pred))

    st.success(f"Predicted Quality: {pred}")
