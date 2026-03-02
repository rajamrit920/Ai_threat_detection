import React, { useEffect, useState } from "react";

export default function ThreatLog() {
  const [logs, setLogs] = useState([]);

  useEffect(() => {
    let mounted = true;
    async function fetchLogs() {
      try {
        const res = await fetch("/logs");
        if (!res.ok) return;
        const json = await res.json();
        if (mounted) setLogs(json || []);
      } catch (err) {
        // ignore during dev
      }
    }
    fetchLogs();
    const id = setInterval(fetchLogs, 4000);
    return () => { mounted = false; clearInterval(id); };
  }, []);

  return (
    <div className="threat-log">
      <div className="log-title">Threat Log</div>
      <div className="log-list">
        {logs.length === 0 && <div className="inner-note">No events yet.</div>}
        {logs.map((l, i) => (
          <div className="log-item" key={i}>
            <div className="log-left">
              <div className="log-type">{l.type}</div>
              <div className="log-time">{new Date(l.ts).toLocaleString()}</div>
            </div>
            <div className="log-right">
              <div className="log-score">{Math.round(l.score*100)}%</div>
            </div>
            <div className="log-summary">{l.summary}</div>
          </div>
        ))}
      </div>
    </div>
  );
}
