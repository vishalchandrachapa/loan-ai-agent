from backend.agents.credit_risk_agent import CreditRiskAgent

agent = CreditRiskAgent()

customer = {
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
}

result = agent.assess(customer)

print(result)