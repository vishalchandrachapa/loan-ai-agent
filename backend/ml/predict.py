import joblib
import pandas as pd

# Load the trained model
model = joblib.load("../models/credit_risk_model.pkl")

# Example applicant
applicant = pd.DataFrame([{
    "Age": 30,
    "Employment_Tenure": 5,
    "Annual_Income": 900000,
    "Credit_Score": 780,
    "Existing_Loans": 1,
    "Debt_to_Income_Ratio": 0.30,
    "Loan_Amount": 300000,
    "Loan_Term_Months": 36,
    "Interest_Rate": 8.5,
    "Payment_History_Score": 95,
    "Days_Past_Due": 0,
    "Missed_Payments_Last_12M": 0,
    "Number_of_Late_Payments": 0,
    "Account_Age_Months": 60,
    "Outstanding_Balance": 100000
}])

prediction = model.predict(applicant)[0]

probability = model.predict_proba(applicant)[0]

default_probability = probability[1]

if default_probability < 0.20:
    recommendation = "APPROVE"

elif default_probability < 0.50:
    recommendation = "REVIEW"

else:
    recommendation = "REJECT"

print("=" * 40)
print("CREDIT RISK ASSESSMENT")
print("=" * 40)

print(f"Prediction: {'Default' if prediction == 1 else 'No Default'}")
print("Raw Probabilities:", probability)
print(f"Default Probability: {default_probability:.6f}")
print(f"Default Probability (%): {default_probability * 100:.4f}%")
print(f"Recommendation: {recommendation}")