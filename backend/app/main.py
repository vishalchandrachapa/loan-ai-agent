from fastapi import FastAPI
from pydantic import BaseModel
from backend.agents.credit_risk_agent import CreditRiskAgent
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# CORS for React
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

agent = CreditRiskAgent()

class LoanRequest(BaseModel):
    income: float
    credit_score: int
    loan_amount: float
    employment_years: float


@app.post("/predict")
def predict(req: LoanRequest):
    result = agent.evaluate(req.dict())
    return result