umpsa-phishguard/
│
├── app.py
├── train.py
├── requirements.txt
├── README.md
│
├── api/
│   ├── virustotal.py
│   ├── phishtank.py
│   └── threat_intelligence.py
│
├── src/
│   ├── url_features.py
│   ├── red_flag_detector.py
│   └── domain_verifier.py
│
├── config/
│   └── umpsa_domains.json
│
├── models/
│   ├── logistic_regression.pkl
│   ├── neural_network.pkl
│   └── best_model.pkl
│
├── data/
│   ├── phishing_url_balanced.csv
│   └── phishing_url_features.csv
│
└── .streamlit/
    └── secrets.toml
