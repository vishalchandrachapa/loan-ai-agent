from pathlib import Path

import joblib
import pandas as pd


class CreditRiskAgent:
    def __init__(self):
        model_path = (
            Path(__file__).resolve().parent.parent
            / "models"
            / "credit_risk_model.pkl"
        )

        self.model = joblib.load(model_path)

    def assess(self, applicant):

        df = pd.DataFrame([applicant])

        prediction = self.model.predict(df)[0]

        probability = self.model.predict_proba(df)[0][1]

        if probability < 0.20:
            recommendation = "APPROVE"
            risk_level = ":LOW"

        elif probability < 0.50:
            recommendation = "REVIEW"
            risk_level = "MEDIUM"

        else:
            recommendation = "REJECT"
            risk_level = "HIGH"

        explanation = []

        if applicant["Credit_Score"] >= 700:
            explanation.append("Excellent credit score")

        if applicant["Payment_History_Score"] >= 80:
            explanation.append("Strong payment history")

        if applicant["Debt_to_Income_Ratio"] <= 0.35:
            explanation.append("Low debt-to-income ratio")

        if applicant["Employment_Tenure"] >= 2:
            explanation.append("Stable employment")

        summary = (
            f"The applicant is classified as {risk_level.lower()} risk. "
            f"The estimated probability of default is {probability * 100:.2f}%. "
            f"Recommendation: {recommendation}."
        )

        return {
            "prediction": "Default" if prediction else "No Default",
            "default_probability": float(round(probability * 100, 2)),
            "risk_level": risk_level,
            "summary": summary,
            "recommendation": recommendation,
            "explanation": explanation
        }