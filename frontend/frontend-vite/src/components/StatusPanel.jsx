import React, { useState, useEffect } from "react";
import radarGif from "../assets/radar_holo.gif";
import hologramFrame from "../assets/hologram_frame.png";

export default function StatusPanel() {
  const [currentTime, setCurrentTime] = useState(new Date());

  useEffect(() => {
    const timer = setInterval(() => setCurrentTime(new Date()), 1000);
    return () => clearInterval(timer);
  }, []);

  return (
    <div className="status-panel">
      <div className="status-header">
        <div className="status-timestamp">
          {currentTime.toLocaleTimeString()}
        </div>
        <div className="status-dot online">
          <span className="pulse-ring"></span>
          <span className="pulse-dot"></span>
          ONLINE
        </div>
      </div>

      <div className="status-body">
        <div className="radar-wrap">
          <img src={radarGif} alt="radar" className="radar-gif" />
          <div className="radar-overlay"></div>
        </div>

        <div className="status-info">
          <div className="stat-card">
            <div className="stat-value">—</div>
            <div className="stat-label">Last Scan</div>
          </div>
          <div className="stat-card">
            <div className="stat-value">—</div>
            <div className="stat-label">System Status</div>
          </div>
          <div className="stat-card">
            <div className="stat-value">0</div>
            <div className="stat-label">Threats</div>
          </div>
        </div>

        <img src={hologramFrame} alt="frame" className="holo-frame" />
      </div>
    </div>
  );
}
