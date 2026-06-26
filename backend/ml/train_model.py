import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# Load dataset
data = pd.read_csv("../data/loan_data.csv")

# Features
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

X = data[features]
y = data["Default_Flag"]

# Split the data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Create and train the model
model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

# Make predictions
predictions = model.predict(X_test)

# Evaluate
print("=" * 50)
print("Model Accuracy")
print("=" * 50)
print(accuracy_score(y_test, predictions))

print("\n")

print("=" * 50)
print("Confusion Matrix")
print("=" * 50)
print(confusion_matrix(y_test, predictions))

print("\n")

print("=" * 50)
print("Classification Report")
print("=" * 50)
print(classification_report(y_test, predictions))

# Save the trained model
joblib.dump(model, "../models/credit_risk_model.pkl")

print("\n✅ Model saved successfully!")