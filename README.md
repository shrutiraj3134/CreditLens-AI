
# 💳 CreditLens AI
### AI-Powered Credit Risk Prediction System

An end-to-end Machine Learning project that predicts whether a loan applicant is likely to default using financial and credit history data. The application provides real-time predictions through a Flask web interface and generates downloadable PDF reports.

---

## 🌐 Live Demo

**Website:** https://creditlens-ai-3csa.onrender.com

## 📂 GitHub Repository

**Repository:** https://github.com/shrutiraj3134/CreditLens-AI

---

# 📸 Application Preview

## 🏠 Home Page


![](assets/home.png)

---

## 📝 Risk Assessment Dashboard


![](assets/dashboard.png)

---

## 📊 Prediction Result


![](assets/result.png)

---

# 🚀 Features

- AI-powered Credit Risk Prediction
- End-to-End Machine Learning Pipeline
- Interactive Flask Web Application
- Real-time Risk Assessment
- XGBoost Model
- SHAP-based Model Explainability (analysis notebook)
- PDF Report Generation
- Responsive User Interface
- Docker Support
- Live Deployment on Render

---

# 🛠 Tech Stack

### Programming

- Python

### Machine Learning

- Scikit-Learn
- XGBoost
- SHAP

### Data Analysis

- Pandas
- NumPy

### Visualization

- Matplotlib
- Seaborn
- Plotly

### Web Development

- Flask
- HTML5
- CSS3
- Bootstrap
- JavaScript

### Deployment

- Render
- Docker

---

# 📊 Dataset

**Dataset Name**

Give Me Some Credit

**Source:** Kaggle – Give Me Some Credit Competition

The dataset contains customer financial information such as:

- Age
- Monthly Income
- Debt Ratio
- Credit Utilization
- Delayed Payment History
- Number of Dependents
- Credit Lines
- Real Estate Loans

Target Variable:

**SeriousDlqin2yrs**

- 0 → Low Risk
- 1 → High Risk

---

# 🤖 Machine Learning Workflow

```
Data Collection
        │
        ▼
Data Cleaning
        │
        ▼
Exploratory Data Analysis
        │
        ▼
Feature Engineering
        │
        ▼
Train-Test Split
        │
        ▼
SMOTE (Class Balancing)
        │
        ▼
Model Training
        │
        ▼
Model Evaluation
        │
        ▼
Best Model Selection (XGBoost)
        │
        ▼
Flask Deployment
```

---

# 📈 Model Performance

| Model | Accuracy | ROC-AUC |
|--------|----------|---------|
| Logistic Regression | 71.88% | 0.735 |
| Random Forest | 89.01% | 0.824 |
| ✅ XGBoost | 87.57% | **0.826** |

**Selected Model:** XGBoost

Reason:
- Highest ROC-AUC Score
- Better Recall on Minority Class
- Strong Generalization Performance

---

# 📁 Project Structure

```text
CreditLens-AI/
│
├── app/
│   ├── app.py
│   ├── templates/
│   └── static/
│
├── assets/
│   ├── home.png
│   ├── dashboard.png
│   └── result.png
│
├── data/
│   ├── raw/
│   └── processed/
│
├── models/
│   ├── credit_model.pkl
│   └── feature_names.pkl
│
├── notebooks/
│   ├── 01_Data_Understanding.ipynb
│   ├── 02_EDA.ipynb
│   ├── 03_Preprocessing.ipynb
│   └── 04_Model_Building.ipynb
│
├── requirements.txt
├── Dockerfile
├── render.yaml
└── README.md
```

---

# ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/shrutiraj3134/CreditLens-AI.git
```

Move into the project folder

```bash
cd CreditLens-AI
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
python app/app.py
```

## Live Demo

https://creditlens-ai-3csa.onrender.com


Open your browser

```
http://127.0.0.1:5000
```

---

# 💡 Future Improvements

- User Authentication
- Database Integration
- Cloud Storage for Reports
- REST API
- Loan Approval Recommendation Engine
- Advanced Explainability Dashboard
- CI/CD Pipeline

---

# 👩‍💻 Developer

**Shruti Raj**

GitHub:
https://github.com/shrutiraj3134

---

# ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.
(Enhanced readme with project documentation)
=======

 5083e19ab8ae50aaf216916e7ddf26949aada574
