# UMPSA Phishing Website Detector (`bsd3513-phishing-detector`)

Group Project for **BSD3513: Introduction to Artificial Intelligence**  
**Pusat Sains Matematik (PSM), Universiti Malaysia Pahang Al-Sultan Abdullah (UMPSA)**

## Project Overview
University students and staff are frequent targets of phishing attacks disguised as **KALAM**, **e-Community**, financial aid portals, or campus Wi-Fi logins. This Streamlit web application uses machine learning to classify URLs as legitimate or phishing and highlights structural red flags.

## Repository Structure
```text
bsd3513-phishing-detector/
├── data/               # Dataset files (phishing_url_features.csv, phishing_url_balanced.csv)
├── models/             # Trained ML model artifacts (.joblib)
├── app.py              # Streamlit web application UI
├── train.py            # Model training & evaluation script
├── requirements.txt    # Python dependencies
└── README.md           # Project documentation
