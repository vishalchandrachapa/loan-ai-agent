import pandas as pd

# Load dataset
data = pd.read_csv("../data/loan_prediction.csv")

# Features (inputs)
features = [
    "Age",
    "Employment_Tenure",
    "Annual_Income",
    "Credit_Score",
    "Existing_Loans",
    "Debt_to_Income_Ratio",
    "Loan_Amount",
    "Loan_Term_Months",
    "Interest_Rate",
    "Payment_History_Score",
    "Days_Past_Due",
    "Missed_Payments_Last_12M",
    "Number_of_Late_Payments",
    "Account_Age_Months",
    "Outstanding_Balance"
]

# Input data
X = data[features]

# Output data
y = data["Default_Flag"]

print("Features Shape:", X.shape)
print("Target Shape:", y.shape)

print("\nFeatures:")
print(X.head())

print("\nTarget:")
print(y.head())