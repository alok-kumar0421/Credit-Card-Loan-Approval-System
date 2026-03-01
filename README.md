# 💳 CreditWise – Credit Card Loan Approval System

An end-to-end Machine Learning web application that predicts whether a credit card loan application will be approved or rejected based on financial and demographic inputs.

This project demonstrates a complete ML workflow including data preprocessing, feature engineering, model comparison, pipeline creation, and deployment using Streamlit.

---

## 🚀 Project Highlights

✔ Data Cleaning & Missing Value Handling  
✔ Feature Engineering (DTI², Credit Score²)  
✔ One-Hot Encoding for categorical variables  
✔ Model Comparison (Logistic Regression, KNN, Naive Bayes)  
✔ Best Model Selected: Gaussian Naive Bayes  
✔ ML Pipeline saved using Scikit-Learn  
✔ Interactive UI built with Streamlit  
✔ Real-time Loan Approval Probability Prediction  

---

## 📊 Model Performance

- Accuracy: 86%+  
- Precision-focused model selection  
- Evaluated using Accuracy, Precision, Recall, F1 Score  
- Confusion Matrix analysis performed  

---

## 🧠 Features Used

- Applicant Income  
- Coapplicant Income  
- Age  
- Dependents  
- Existing Loans  
- Savings  
- Collateral Value  
- Loan Amount  
- Loan Term  
- Credit Score  
- DTI Ratio (Squared Feature)  
- Credit Score (Squared Feature)  
- Encoded categorical features  

---

## 🛠 Tech Stack

- Python  
- Scikit-Learn  
- Streamlit  
- NumPy  
- Joblib  

---

## 📦 Model Information

The application uses a pre-trained ML pipeline saved as:

model.pkl

The pipeline includes:
- StandardScaler  
- Gaussian Naive Bayes  

Note: The dataset is NOT required at runtime because the trained model pipeline is already serialized.

---

## ▶ Run Locally

Clone the repository:

git clone https://github.com/alok-kumar0421/Credit-Card-Loan-Approval-System.git
cd credit-card-loan-approval-ml

Install dependencies:

pip install -r requirements.txt

Run the application:

streamlit run app.py

---

## 🌐 Deployment

This application can be deployed on:

- Streamlit Cloud  
- Render  
- Railway  
- Any Python-supported cloud platform  

---

## 👨‍💻 Author

Alok Kumar  
Aspiring Data Scientist | Machine Learning Enthusiast  

---

## 📌 Future Improvements

- Add SHAP-based model explainability  
- Automate cloud deployment  
- Add model versioning  
- Create REST API endpoint  
- Improve UI with advanced analytics dashboard  