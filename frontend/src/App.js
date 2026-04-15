import { useState } from "react";
import axios from "axios";
import "./app.css";

export default function App() {
  const [name, setName] = useState("");
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(false);

  const analyze = async () => {
    if (!name) return;

    setLoading(true);

    try {
      const res = await axios.post("http://localhost:5000/analyze", { name });
      setData(res.data);
    } catch (err) {
      console.log(err);
    }

    setLoading(false);
  };

  return (
    <div className="container">
      <div className="card">
        <h1>🚀 AI Brand Analyzer</h1>
        <p className="subtitle">
          Check domain availability, score, brand quality & trademark risk
        </p>

        <div className="searchBox">
          <input
            type="text"
            placeholder="Enter brand name..."
            value={name}
            onChange={(e) => setName(e.target.value)}
          />

          <button onClick={analyze}>
            {loading ? "Analyzing..." : "Analyze"}
          </button>
        </div>

        {data && (
          <div className="results">
            <h2>Results</h2>

            <div className="grid">
              <div className="box">
                <span>🌐 Domain</span>
                <strong>{data.domain}</strong>
              </div>

              <div className="box">
                <span>⭐ Score</span>
                <strong>{data.score}</strong>
              </div>

              <div className="box">
                <span>🏢 Industry</span>
                <strong>{data.industry}</strong>
              </div>

              <div className="box">
                <span>⚖ Trademark</span>
                <strong>{data.trademark}</strong>
              </div>

              <div className="box">
                <span>📷 Instagram</span>
                <strong>{data.instagram}</strong>
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
