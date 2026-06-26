from fastapi import FastAPI

from backend.agents.credit_risk_agent import CreditRiskAgent
from backend.schemas.loan_application import LoanApplication

app = FastAPI(
    title="Credit Risk AI Agent",
    description="AI-powered Loan Approval System",
    version="1.0.0"
)

agent = CreditRiskAgent()


@app.get("/")
def home():
    return {
        "message": "Welcome to the Credit Risk AI Agent!"
    }


@app.post("/predict")
def predict(application: LoanApplication):

    result = agent.assess(application.model_dump())

    return result