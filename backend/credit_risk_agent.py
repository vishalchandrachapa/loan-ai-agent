print("===== Credit Risk Agent =====")

income = int(input("Annual Income (₹): "))
loan_amount = int(input("Loan Amount (₹): "))
credit_score = int(input("Credit Score: "))

# Calculate Loan-to-Income Ratio
loan_to_income_ratio = loan_amount / income

print("\nApplicant Summary")
print("------------------")
print(f"Income: ₹{income}")
print(f"Loan Amount: ₹{loan_amount}")
print(f"Credit Score: {credit_score}")
print(f"Loan-to-Income Ratio: {loan_to_income_ratio:.2f}")