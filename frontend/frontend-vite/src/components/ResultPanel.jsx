import React, { useEffect, useState } from "react";

export default function ResultPanel() {
  const [last, setLast] = useState(null);

  useEffect(() => {
    // demo: read last detection from localStorage if available
    try {
      const raw = localStorage.getItem("lastDetection");
      if (raw) setLast(JSON.parse(raw));
    } catch (e) { }
  }, []);

  return (
    <div className="result-panel">
      <div className="result-title">Detection Output</div>
      {!last && <div className="inner-note">No detections yet.</div>}

      {last && (
        <div className="detection-card">
          <div className="detection-header">
            <div className="detection-class">{last.class}</div>
            <div className="detection-score">{Math.round(last.score*100)}%</div>
          </div>
          <pre className="detection-json">{JSON.stringify(last, null, 2)}</pre>
        </div>
      )}
    </div>
  );
}
