import { useState } from "react";

export default function App() {
  const [form, setForm] = useState({
    income: "",
    credit_score: "",
    loan_amount: "",
    employment_years: "",
  });

  const [result, setResult] = useState<any>(null);

  const API_URL = "https://loan-ai-agent.onrender.com";

  const handleChange = (e: any) => {
    setForm({ ...form, [e.target.name]: e.target.value });
  };

  const submit = async () => {
    const res = await fetch("http://127.0.0.1:8000/predict", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        income: Number(form.income),
        credit_score: Number(form.credit_score),
        loan_amount: Number(form.loan_amount),
        employment_years: Number(form.employment_years),
      }),
    });

    const data = await res.json();
    setResult(data);
  };

  return (
    <div style={{ padding: 30, fontFamily: "Arial" }}>
      <h2>Loan AI Agent</h2>

      <input name="income" placeholder="Income" onChange={handleChange} />
      <br />
      <input name="credit_score" placeholder="Credit Score" onChange={handleChange} />
      <br />
      <input name="loan_amount" placeholder="Loan Amount" onChange={handleChange} />
      <br />
      <input name="employment_years" placeholder="Employment Years" onChange={handleChange} />
      <br />

      <button onClick={submit}>Predict</button>

      {result && (
        <div style={{ marginTop: 20 }}>
          <h3>Decision: {result.decision}</h3>
          <p>Risk Score: {result.risk_score}</p>

          <ul>
            {result.reasons.map((r: string, i: number) => (
              <li key={i}>{r}</li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
}