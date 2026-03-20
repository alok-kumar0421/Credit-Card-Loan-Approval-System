import streamlit as st
import numpy as np
import joblib
from streamlit_option_menu import option_menu

st.set_page_config(page_title="CreditWise", layout="wide")

# Load pipeline model
model = joblib.load("model.pkl")

# Sidebar
with st.sidebar:
    selected = option_menu(
        menu_title="CreditWise",
        options=["Loan Predictor"],
        icons=["cash-stack"],
        default_index=0,
    )

st.title("💳 Credit Card Loan Approval System")

col1, col2 = st.columns(2)

with col1:
    Applicant_Income = st.number_input("Applicant Income", value=10000)
    Coapplicant_Income = st.number_input("Coapplicant Income", value=5000)
    Age = st.slider("Age", 18, 60, 30)
    Dependents = st.selectbox("Dependents", [0,1,2,3])
    Savings = st.number_input("Savings", value=10000)
    Collateral_Value = st.number_input("Collateral Value", value=25000)

with col2:
    Loan_Amount = st.number_input("Loan Amount", value=20000)
    Loan_Term = st.selectbox("Loan Term (months)", [12,24,36,48])
    Credit_Score = st.slider("Credit Score", 300, 850, 650)
    DTI_Ratio = st.slider("DTI Ratio", 0.0, 1.0, 0.3)
    Existing_Loans = st.selectbox("Existing Loans", [0,1,2,3])

Education_Level = st.selectbox("Education Level", [0,1])
Employment_Status = st.selectbox("Employment Status", ["Salaried","Self-employed","Unemployed"])
Marital_Status = st.selectbox("Marital Status", ["Married","Single"])
Loan_Purpose = st.selectbox("Loan Purpose", ["Car","Education","Home","Personal"])
Property_Area = st.selectbox("Property Area", ["Rural","Semiurban","Urban"])
Gender = st.selectbox("Gender", ["Female","Male"])
Employer_Category = st.selectbox("Employer Category", ["Government","MNC","Private","Unemployed"])

if st.button("🚀 Check Loan Eligibility"):

    # Encoding
    Employment_Status_Salaried = 1 if Employment_Status=="Salaried" else 0
    Employment_Status_Self = 1 if Employment_Status=="Self-employed" else 0
    Employment_Status_Unemp = 1 if Employment_Status=="Unemployed" else 0
    Marital_Status_Single = 1 if Marital_Status=="Single" else 0
    Loan_Purpose_Car = 1 if Loan_Purpose=="Car" else 0
    Loan_Purpose_Education = 1 if Loan_Purpose=="Education" else 0
    Loan_Purpose_Home = 1 if Loan_Purpose=="Home" else 0
    Loan_Purpose_Personal = 1 if Loan_Purpose=="Personal" else 0
    Property_Area_Semiurban = 1 if Property_Area=="Semiurban" else 0
    Property_Area_Urban = 1 if Property_Area=="Urban" else 0
    Gender_Male = 1 if Gender=="Male" else 0
    Employer_Category_Gov = 1 if Employer_Category=="Government" else 0
    Employer_Category_MNC = 1 if Employer_Category=="MNC" else 0
    Employer_Category_Private = 1 if Employer_Category=="Private" else 0
    Employer_Category_Unemp = 1 if Employer_Category=="Unemployed" else 0

    DTI_Ratio_sq = DTI_Ratio ** 2
    Credit_Score_sq = Credit_Score ** 2

    input_data = np.array([[

        Applicant_Income,
        Coapplicant_Income,
        Age,
        Dependents,
        Existing_Loans,
        Savings,
        Collateral_Value,
        Loan_Amount,
        Loan_Term,
        Education_Level,
        Employment_Status_Salaried,
        Employment_Status_Self,
        Employment_Status_Unemp,
        Marital_Status_Single,
        Loan_Purpose_Car,
        Loan_Purpose_Education,
        Loan_Purpose_Home,
        Loan_Purpose_Personal,
        Property_Area_Semiurban,
        Property_Area_Urban,
        Gender_Male,
        Employer_Category_Gov,
        Employer_Category_MNC,
        Employer_Category_Private,
        Employer_Category_Unemp,
        DTI_Ratio_sq,
        Credit_Score_sq
    ]])

    prediction = model.predict(input_data)
    probability = model.predict_proba(input_data)[0][1]

    st.markdown("---")

    if prediction[0] == 1:
        st.success(f"✅ LOAN APPROVED\n\nApproval Probability: {round(probability*100,2)}%")
        st.balloons()
    else:
        st.error(f"❌ LOAN REJECTED\n\nRejection Probability: {round((1-probability)*100,2)}%")