import streamlit as st
import pandas as pd
from xgboost import XGBClassifier

# -------------------------
# Sample Dataset
# -------------------------
data = {
    "Income": [50000, 20000, 70000, 25000, 60000, 30000, 80000, 15000, 90000, 22000],
    "Credit_Score": [750, 400, 800, 350, 720, 500, 820, 300, 850, 420],
    "Loan_Amount": [200000, 500000, 150000, 400000, 100000, 300000, 120000, 450000, 90000, 350000],
    "Identity_Verified": ["Yes", "No", "Yes", "No", "Yes", "No", "Yes", "No", "Yes", "No"],
    "Is_Fraud": [0, 1, 0, 1, 0, 1, 0, 1, 0, 1]
}

df = pd.DataFrame(data)

# -------------------------
# Encoding (IMPORTANT FIX)
# -------------------------
df["Identity_Verified"] = df["Identity_Verified"].map({"Yes": 1, "No": 0})

# -------------------------

# Split Features & Target
# -------------------------
X = df.drop("Is_Fraud", axis=1)
y = df["Is_Fraud"]

# -------------------------
# Train Model
# -------------------------
model = XGBClassifier(eval_metric="logloss")
model.fit(X, y)

# -------------------------
# Streamlit UI
# -------------------------
st.title("🏦 Loan Fraud Detection App")

income = st.number_input("Income", 1000, 1000000)
credit = st.number_input("Credit Score", 300, 900)
loan = st.number_input("Loan Amount", 1000, 1000000)
identity = st.selectbox("Identity Verified", ["Yes", "No"])

# -------------------------
# Convert Input (FIXED)
# -------------------------
identity_map = {"Yes": 1, "No": 0}
identity_val = identity_map[identity]

# -------------------------
# Prediction
# -------------------------
if st.button("Predict Fraud"):
    input_data = pd.DataFrame([[income, credit, loan, identity_val]],
                              columns=["Income", "Credit_Score", "Loan_Amount", "Identity_Verified"])

    result = model.predict(input_data)

    if result[0] == 1:
        st.error("⚠ Fraud Detected")
    else:
        st.success("✅ Not Fraud")