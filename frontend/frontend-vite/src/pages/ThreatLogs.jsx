import React, { useEffect, useState } from "react";
import Sidebar from "../components/Sidebar";
import { apiFetch, API_BASE_URL } from "../utils/api";
import "../styles/dashboard.css";

export default function ThreatLogs() {
  const [threats, setThreats] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    let mounted = true;

    async function fetchThreats() {
      try {
        setLoading(true);
        const data = await apiFetch("/threats/all");
        if (mounted) {
          setThreats(data || []);
          setError(null);
        }
      } catch (err) {
        if (mounted) {
          if (err.message === 'BACKEND_OFFLINE') {
            setError("Backend server is not running. Please start the server at http://localhost:8000");
          } else {
            setError("Failed to load threats. Please try again.");
          }
        }
      } finally {
        if (mounted) {
          setLoading(false);
        }
      }
    }

    fetchThreats();
    // Refresh every 5 seconds
    const interval = setInterval(fetchThreats, 5000);

    return () => {
      mounted = false;
      clearInterval(interval);
    };
  }, []);

  const getThreatType = (threat) => {
    if (threat.type === "manual") {
      return "Manual Report";
    }
    return threat.threat_type || threat.class || "Unknown";
  };

  const getThreatDescription = (threat) => {
    if (threat.threat_description) {
      return threat.threat_description;
    }
    if (threat.class) {
      return `${threat.class} detected`;
    }
    return "Threat detected";
  };

  return (
    <div className="tactical-root">
      <Sidebar />

      <main className="threat-logs-main" style={{ gridColumn: "2 / 4" }}>
        <div className="glass-box threat-logs-container">
          <div className="threat-logs-header">
            <h2 className="panel-title">Threat Logs</h2>
            <div className="threat-count">
              {loading ? "Loading..." : `${threats.length} threats`}
            </div>
          </div>

          {error && (
            <div className="threat-logs-error">
              <span>⚠️</span> {error}
            </div>
          )}

          {loading && threats.length === 0 ? (
            <div className="threat-logs-loading">
              <div className="loading-spinner"></div>
              <p>Loading threats...</p>
            </div>
          ) : threats.length === 0 ? (
            <div className="threat-logs-empty">
              <div className="empty-icon">✓</div>
              <p>No threats recorded</p>
              <p className="empty-subtitle">All clear. No threats have been detected or reported.</p>
            </div>
          ) : (
            <div className="threat-logs-list">
              {threats.map((threat, index) => (
                <div key={threat._id || index} className="threat-log-item">
                  <div className="threat-log-header">
                    <div className="threat-log-left">
                      <span className="threat-type">{getThreatType(threat)}</span>
                      <span className="threat-time">
                        {new Date(threat.timestamp).toLocaleString()}
                      </span>
                    </div>
                    <div className="threat-log-right">
                      {threat.confidence && (
                        <span className="threat-confidence">
                          {Math.round(threat.confidence * 100)}%
                        </span>
                      )}
                      <span className={`threat-status ${threat.status || "pending"}`}>
                        {threat.status || "pending"}
                      </span>
                    </div>
                  </div>
                  <div className="threat-log-description">
                    {getThreatDescription(threat)}
                  </div>
                  
                  {/* Display annotated frames if available */}
                  {threat.annotated_frame_ids && threat.annotated_frame_ids.length > 0 && (
                    <div className="threat-log-images">
                      <div className="images-header">
                        <span>Detected Frames ({threat.annotated_frame_ids.length})</span>
                      </div>
                      <div className="images-grid">
                        {threat.annotated_frame_ids.map((frameInfo, idx) => (
                          <div key={idx} className="frame-image-container">
                            <img
                              src={`${API_BASE_URL}/threats/frame/${frameInfo.frame_id}`}
                              alt={`Frame ${frameInfo.frame_number}`}
                              className="frame-image"
                              loading="lazy"
                            />
                            <div className="frame-info">
                              Frame {frameInfo.frame_number} @ {frameInfo.timestamp?.toFixed(1)}s
                            </div>
                          </div>
                        ))}
                      </div>
                    </div>
                  )}
                  
                  {threat.source && (
                    <div className="threat-log-source">
                      Source: {threat.source}
                    </div>
                  )}
                </div>
              ))}
            </div>
          )}
        </div>
      </main>
    </div>
  );
}

