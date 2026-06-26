from pathlib import Path

import joblib
import pandas as pd


class CreditRiskAgent:
    def __init__(self):
        pass

    def evaluate(self, data: dict):
        income = data.get("income", 0)
        credit_score = data.get("credit_score", 0)
        loan_amount = data.get("loan_amount", 0)
        employment_years = data.get("employment_years", 0)

        # --- SIMPLE RISK LOGIC ---
        risk_score = 0

        if credit_score < 550:
            risk_score += 40
        elif credit_score < 650:
            risk_score += 20

        if income < 30000:
            risk_score += 20

        if loan_amount > income * 0.5:
            risk_score += 20

        if employment_years < 1:
            risk_score += 10

        # --- DECISION ---
        if risk_score >= 50:
            decision = "REJECT"
        else:
            decision = "APPROVE"

        # --- EXPLANATION ---
        reasons = []
        if credit_score < 650:
            reasons.append("Low credit score")
        if income < 30000:
            reasons.append("Low income")
        if loan_amount > income * 0.5:
            reasons.append("High loan-to-income ratio")
        if employment_years < 1:
            reasons.append("Low employment stability")

        return {
            "decision": decision,
            "risk_score": risk_score,
            "reasons": reasons
        }