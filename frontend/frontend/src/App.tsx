import { useState } from "react";
import { predictRisk } from "./api/predict";

type FormData = {
  income: number;
  credit_score: number;
  loan_amount: number;
  employment_years: number;
};

function App() {
  const [form, setForm] = useState<FormData>({
    income: 50000,
    credit_score: 700,
    loan_amount: 20000,
    employment_years: 3,
  });

  const [result, setResult] = useState<any>(null);
  const [loading, setLoading] = useState(false);

  const handleChange = (e: any) => {
    setForm({ ...form, [e.target.name]: Number(e.target.value) });
  };

  const handleSubmit = async () => {
    setLoading(true);
    const res = await predictRisk(form);
    setResult(res);
    setLoading(false);
  };

  const getColor = (rec: string) => {
    if (rec === "APPROVE") return "green";
    if (rec === "REVIEW") return "orange";
    return "red";
  };

  return (
    <div style={{ padding: 30, fontFamily: "Arial" }}>
      <h1>🧠 Credit Risk AI Agent</h1>

      <div style={{ display: "grid", gap: 10, maxWidth: 400 }}>
        <input name="income" placeholder="Income" onChange={handleChange} />
        <input name="credit_score" placeholder="Credit Score" onChange={handleChange} />
        <input name="loan_amount" placeholder="Loan Amount" onChange={handleChange} />
        <input name="employment_years" placeholder="Employment Years" onChange={handleChange} />

        <button onClick={handleSubmit}>
          {loading ? "Analyzing..." : "Predict Risk"}
        </button>
      </div>

      {result && (
        <div style={{ marginTop: 30, padding: 20, border: "1px solid #ccc" }}>
          <h2>Result</h2>

          <p>
            <b>Prediction:</b> {result.prediction}
          </p>

          <p>
            <b>Default Probability:</b>{" "}
            {(result.default_probability * 100).toFixed(2)}%
          </p>

          <p style={{ color: getColor(result.recommendation) }}>
            <b>Recommendation:</b> {result.recommendation}
          </p>

          <h3>Explanation</h3>
          <ul>
            {result.explanation?.map((item: string, i: number) => (
              <li key={i}>{item}</li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
}

export default App;