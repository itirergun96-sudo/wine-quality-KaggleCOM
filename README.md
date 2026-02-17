---
title: Wine Quality Ordinal Regression
emoji: 🍷
colorFrom: indigo
colorTo: pink
sdk: streamlit
sdk_version: 1.30.0
app_file: src/app.py
pinned: false
---

# 🍷 Wine Quality Ordinal Regression

Bu proje, şarapların kimyasal özelliklerinden kalite skorunu tahmin eden uçtan uca bir makine öğrenmesi pipeline’ıdır. Kaggle Playground yarışması kapsamında hızlı ve tekrar üretilebilir bir baseline model oluşturmak amacıyla geliştirilmiştir.

## 🚀 Amaç

Kimyasal analiz verilerinden şarap kalitesini tahmin ederek otomatik kalite değerlendirme sistemi kurmak.

Bu çalışma:

- hızlı ML pipeline geliştirme
- temiz submission üretme
- deploy edilebilir model hazırlama

odaklı bir sprint projesidir.

---

## 📊 Veri Seti

Dataset şarapların kimyasal özelliklerini içerir. Hedef değişken ordinal kalite skorudur. Her satır bir şarap örneğini temsil eder.

---

## 🧠 Model

Baseline model: **Random Forest Regressor**

Ağaç tabanlı model:

- ölçekleme gerektirmez
- ordinal yapıyı iyi yakalar
- stabil çalışır

---

## ⚙️ Pipeline

1. Data Loading  
2. Exploratory Data Analysis  
3. Feature Engineering  
4. Model Training  
5. Validation  
6. Submission Generation  
7. Model Saving  

---

## Demo

https://huggingface.co/spaces/abmias/wine-quality-KaggleCOM
