import React, { useState } from "react";

import Sidebar from "../components/Sidebar.jsx";
import StatusPanel from "../components/StatusPanel.jsx";
import ThreatInput from "../components/ThreatInput.jsx";
import DetectionOutput from "../components/DetectionOutput.jsx";
import ThreatLogPreview from "../components/ThreatLogPreview.jsx";
import CameraPanel from "../components/CameraPanel.jsx";

import "../styles/dashboard.css";

export default function HomeDashboard() {
  const [submittedThreat, setSubmittedThreat] = useState(null);
  const [cameraDetection, setCameraDetection] = useState(null);

  const handleThreatSubmit = (threat) => {
    setSubmittedThreat(threat);
  };

  const handleCameraDetection = (detection) => {
    setCameraDetection(detection);
    // Update submittedThreat so DetectionOutput shows it
    // If detection is null (camera stopped), clear the submitted threat
    if (detection) {
      setSubmittedThreat(detection);
    } else {
      // Only clear if the last detection was from camera
      // Don't clear if user submitted a file
      if (submittedThreat && submittedThreat.fileType === "camera") {
        setSubmittedThreat(null);
      }
    }
  };

  return (
    <div className="tactical-root">
      {/* Sidebar - Left Column */}
      <Sidebar />

      {/* Main Grid - Middle + Right Columns */}
      <div className="main-grid">

        {/* Top Row - Tile 1: System Status */}
        <div className="glass-box">
          <h3 className="panel-title">System Status</h3>
          <StatusPanel />
        </div>

        {/* Top Row - Tile 2: Threat Input */}
        <div className="glass-box">
          <ThreatInput onThreatSubmit={handleThreatSubmit} />
        </div>

        {/* Top Row - Tile 3: Detection Output */}
        <div className="glass-box">
          <h3 className="panel-title">Detection Output</h3>
          <DetectionOutput threat={submittedThreat} />
        </div>

        {/* Bottom Row - Left: Threat Log Preview */}
        <div className="glass-box threat-log-area">
          <h3 className="panel-title">Recent Threats</h3>
          <ThreatLogPreview />
        </div>

        {/* Bottom Row - Right: Real-Time Detection (Camera Panel) */}
        <div className="glass-box camera-panel-area">
          <h3 className="panel-title">Real-Time Detection</h3>
          <CameraPanel onDetectionUpdate={handleCameraDetection} />
        </div>

      </div>
    </div>
  );
}

