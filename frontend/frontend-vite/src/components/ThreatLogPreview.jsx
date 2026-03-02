import React, { useEffect, useState } from "react";
import { apiFetch, API_BASE_URL } from "../utils/api";

export default function ThreatLogPreview() {
    const [logs, setLogs] = useState([]);
    const [backendOnline, setBackendOnline] = useState(true);

    useEffect(() => {
        let mounted = true;
        async function fetchLogs() {
            try {
                const json = await apiFetch("/threats/all");
                if (mounted) {
                    setLogs(json?.slice(0, 5) || []); // Show only first 5 logs
                    setBackendOnline(true);
                }
            } catch (err) {
                if (mounted) {
                    if (err.message === 'BACKEND_OFFLINE') {
                        setBackendOnline(false);
                    }
                    // Silently handle other errors
                }
            }
        }
        fetchLogs();
        const id = setInterval(fetchLogs, 4000);
        return () => {
            mounted = false;
            clearInterval(id);
        };
    }, []);

    const getThreatType = (threat) => {
        if (threat.type === "manual") {
            return "Manual Report";
        }
        return threat.threat_type || threat.class || "Threat";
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

    const getSeverityClass = (threat) => {
        if (threat.confidence) {
            if (threat.confidence >= 0.7) return "severity-high";
            if (threat.confidence >= 0.4) return "severity-medium";
            return "severity-low";
        }
        return "severity-medium";
    };

    return (
        <div className="threat-log-preview">
            <div className="log-scroll">
                {!backendOnline && (
                    <div className="inner-note backend-offline">
                        <div className="empty-icon">⚠️</div>
                        <div>Backend server offline</div>
                        <small>Please start the server to view threats</small>
                    </div>
                )}
                {backendOnline && logs.length === 0 && (
                    <div className="inner-note">
                        <div className="empty-icon">✓</div>
                        <div>All clear. No threats detected.</div>
                    </div>
                )}
                {backendOnline && logs.map((l, i) => (
                    <div className={`log-item ${getSeverityClass(l)}`} key={l._id || i}>
                        <div className="log-header">
                            <span className="log-type">{getThreatType(l)}</span>
                            {l.confidence && (
                                <span className="log-badge">
                                    {Math.round(l.confidence * 100)}%
                                </span>
                            )}
                        </div>
                        <div className="log-time">{new Date(l.timestamp).toLocaleString()}</div>
                        <div className="log-summary">{getThreatDescription(l)}</div>
                        
                        {/* Show first annotated frame if available */}
                        {l.annotated_frame_ids && l.annotated_frame_ids.length > 0 && (
                            <div className="log-preview-image">
                                <img
                                    src={`${API_BASE_URL}/threats/frame/${l.annotated_frame_ids[0].frame_id}`}
                                    alt="Detection frame"
                                    className="preview-frame-img"
                                    loading="lazy"
                                />
                                {l.annotated_frame_ids.length > 1 && (
                                    <div className="more-frames-indicator">
                                        +{l.annotated_frame_ids.length - 1} more
                                    </div>
                                )}
                            </div>
                        )}
                    </div>
                ))}
            </div>
        </div>
    );
}
