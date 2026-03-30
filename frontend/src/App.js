import { useState, useEffect } from "react";
import "./App.css";

function ScoreBar({ score }) {
  const color = score > 7 ? "#ef4444" : score > 4 ? "#f97316" : "#22c55e";
  return (
    <div className="score-bar-wrapper">
      <div className="score-bar-bg">
        <div
          className="score-bar-fill"
          style={{ width: `${score * 10}%`, backgroundColor: color }}
        />
      </div>
      <span className="score-label">{score.toFixed(1)}</span>
    </div>
  );
}

function SourceCard({ source, rank }) {
  const [expanded, setExpanded] = useState(false);

  return (
    <div className="card">
      <div className="card-header" onClick={() => setExpanded(!expanded)}>
        <div className="rank-name">
          <span className="rank">#{rank}</span>
          <span className="source-name">{source.name}</span>
        </div>
        <div className="card-right">
          <ScoreBar score={source.avg_score} />
          <span className="chevron">{expanded ? "▲" : "▼"}</span>
        </div>
      </div>

      {expanded && (
        <div className="headlines">
          {source.headlines.map((h, i) => (
            <div key={i} className="headline-row">
              <span className="headline-text">{h.text}</span>
              <ScoreBar score={h.score} />
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

export default function App() {
  const [data, setData] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    fetch(process.env.REACT_APP_API_URL || "http://127.0.0.1:8000/leaderboard")
      .then((res) => res.json())
      .then((json) => {
        setData(json);
        setLoading(false);
      })
      .catch(() => {
        setError("Couldn't connect to backend. Is it running?");
        setLoading(false);
      });
  }, []);

  return (
    <div className="app">
      <div className="header">
        <h1>📰 Media Sensationalism Tracker</h1>
        <p>Which outlets are the most emotionally charged right now?</p>
      </div>

      {loading && <div className="status">Loading headlines...</div>}
      {error && <div className="status error">{error}</div>}

      <div className="leaderboard">
        {data.map((source, i) => (
          <SourceCard key={source.id} source={source} rank={i + 1} />
        ))}
      </div>
    </div>
  );
}