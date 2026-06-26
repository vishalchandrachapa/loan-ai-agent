from pydantic import BaseModel


class LoanApplication(BaseModel):
    Age: int
    Employment_Tenure: float
    Annual_Income: int
    Credit_Score: int
    Existing_Loans: int
    Debt_to_Income_Ratio: float
    Loan_Amount: int
    Loan_Term_Months: int
    Interest_Rate: float
    Payment_History_Score: int
    Days_Past_Due: int
    Missed_Payments_Last_12M: int
    Number_of_Late_Payments: int
    Account_Age_Months: int
    Outstanding_Balance: int