import React, { useEffect, useState } from "react";
import "../styles/dashboard.css";

export default function DetectionOutput({ threat }) {
  const [alertVisible, setAlertVisible] = useState(false);
  const hasWeapon = threat && threat.hasWeapon;
  const hasFire = threat && threat.hasFire;
  const hasThreats = threat && threat.hasThreats;
  const detections = threat?.detections || [];
  const weaponCount = threat?.weaponDetections || 0;
  const fireCount = threat?.fireDetections || 0;

  useEffect(() => {
    if (hasThreats) {
      setAlertVisible(true);
      // Auto-hide alert after 10 seconds
      const timer = setTimeout(() => {
        setAlertVisible(false);
      }, 10000);
      return () => clearTimeout(timer);
    } else {
      setAlertVisible(false);
    }
  }, [hasThreats]);

  // Group detections by threat type and class
  const detectionsByThreatType = detections.reduce((acc, det) => {
    const threatType = det.threat_type || "unknown";
    const className = det.class_name || "Unknown";
    const key = `${threatType}_${className}`;
    
    if (!acc[threatType]) {
      acc[threatType] = {};
    }
    if (!acc[threatType][className]) {
      acc[threatType][className] = [];
    }
    acc[threatType][className].push(det);
    return acc;
  }, {});

  return (
    <div className="detection-panel">
      {/* Radar Animation */}
      <div className="radar-container">
        <div className="radar-circle"></div>
        <div className="radar-crosshair-h"></div>
        <div className="radar-crosshair-v"></div>
        <div className="radar-sweep"></div>
      </div>

      {/* Alert Message */}
      {alertVisible && hasThreats && (
        <div className={`weapon-alert ${hasFire ? 'fire-alert' : ''}`}>
          <div className="alert-icon">
            {hasFire ? '🔥' : '🚨'}
          </div>
          <div className="alert-content">
            <div className="alert-title">
              {hasWeapon && hasFire ? 'THREATS DETECTED!' : 
               hasFire ? 'FIRE/SMOKE DETECTED!' : 
               'WEAPON DETECTED!'}
            </div>
            <div className="alert-message">
              {hasWeapon && `${weaponCount} weapon(s)`}
              {hasWeapon && hasFire && ' & '}
              {hasFire && `${fireCount} fire/smoke detection(s)`}
              {' found in analysis'}
            </div>
          </div>
          <button
            className="alert-close"
            onClick={() => setAlertVisible(false)}
          >
            ×
          </button>
        </div>
      )}

      {/* Detection Status */}
      <div className="detection-status">
        {hasThreats ? (
          <>
            <div className="status-icon">
              {hasFire ? '🔥' : '⚠️'}
            </div>
            <div className="status-text active">
              {hasWeapon && hasFire ? 'THREATS DETECTED' : 
               hasFire ? 'FIRE/SMOKE DETECTED' : 
               'WEAPON DETECTED'}
            </div>
          </>
        ) : threat ? (
          <>
            <div className="status-icon">✓</div>
            <div className="status-text">NO THREATS DETECTED</div>
          </>
        ) : (
          <>
            <div className="status-icon">✓</div>
            <div className="status-text">NO THREATS DETECTED</div>
          </>
        )}
      </div>

      {/* Detection Details */}
      {hasThreats && detections.length > 0 && (
        <div className="detection-details">
          <div className="detection-summary">
            <span className="summary-label">Total Detections:</span>
            <span className="summary-value">{detections.length}</span>
            {hasWeapon && (
              <span className="summary-badge weapon-badge">
                {weaponCount} Weapon{weaponCount !== 1 ? 's' : ''}
              </span>
            )}
            {hasFire && (
              <span className="summary-badge fire-badge">
                {fireCount} Fire/Smoke
              </span>
            )}
          </div>
          
          {/* Weapon Detections */}
          {hasWeapon && detectionsByThreatType.weapon && (
            <div className="detection-section">
              <div className="detection-section-title">
                <span className="section-icon">⚠️</span>
                WEAPON DETECTIONS
              </div>
              {Object.entries(detectionsByThreatType.weapon).map(([className, classDets]) => (
                <div key={className} className="detection-item">
                  <div className="detection-header">
                    <span className="detection-class">{className.toUpperCase()}</span>
                    <span className="detection-count">{classDets.length} detected</span>
                  </div>
                  <div className="detection-list">
                    {classDets.slice(0, 3).map((det, idx) => (
                      <div key={idx} className="detection-entry">
                        <span className="detection-confidence">
                          {(det.confidence * 100).toFixed(1)}%
                        </span>
                        <span className="detection-frame">
                          {threat.fileType === "video" 
                            ? `Frame ${det.frame_number} @ ${det.timestamp?.toFixed(1)}s`
                            : threat.fileType === "camera"
                            ? `Live Frame ${det.frame_number || threat.frameNumber || 0}`
                            : "Image"}
                        </span>
                      </div>
                    ))}
                    {classDets.length > 3 && (
                      <div className="detection-more">
                        +{classDets.length - 3} more
                      </div>
                    )}
                  </div>
                </div>
              ))}
            </div>
          )}

          {/* Fire/Smoke Detections */}
          {hasFire && detectionsByThreatType.fire_smoke && (
            <div className="detection-section">
              <div className="detection-section-title">
                <span className="section-icon">🔥</span>
                FIRE/SMOKE DETECTIONS
              </div>
              {Object.entries(detectionsByThreatType.fire_smoke).map(([className, classDets]) => (
                <div key={className} className="detection-item fire-detection-item">
                  <div className="detection-header">
                    <span className="detection-class">{className.toUpperCase()}</span>
                    <span className="detection-count">{classDets.length} detected</span>
                  </div>
                  <div className="detection-list">
                    {classDets.slice(0, 3).map((det, idx) => (
                      <div key={idx} className="detection-entry">
                        <span className="detection-confidence">
                          {(det.confidence * 100).toFixed(1)}%
                        </span>
                        <span className="detection-frame">
                          {threat.fileType === "video" 
                            ? `Frame ${det.frame_number} @ ${det.timestamp?.toFixed(1)}s`
                            : threat.fileType === "camera"
                            ? `Live Frame ${det.frame_number || threat.frameNumber || 0}`
                            : "Image"}
                        </span>
                      </div>
                    ))}
                    {classDets.length > 3 && (
                      <div className="detection-more">
                        +{classDets.length - 3} more
                      </div>
                    )}
                  </div>
                </div>
              ))}
            </div>
          )}

          {threat?.fileName && (
            <div className="detection-timestamp">
              {threat.fileType === "video" ? "Video" : 
               threat.fileType === "camera" ? "Live Camera" : "Image"}: {threat.fileName} | 
              {threat.fileType === "video" && ` Processed: ${threat.processedFrames}/${threat.totalFrames} frames`}
              {threat.fileType === "camera" && ` Frame: ${threat.frameNumber || 0}`}
            </div>
          )}
        </div>
      )}

      {threat && !hasThreats && (
        <div className="detection-details">
          <div className="detection-item">
            <div className="detection-header">
              <span className="detection-class">Analysis Complete</span>
            </div>
            <div className="detection-description">
              <span className="coord-value">
                {threat.fileType === "camera" 
                  ? "No threats detected in live feed"
                  : `No threats detected in ${threat.processedFrames || 1} processed ${threat.fileType === "video" ? "frames" : "image"}`}
              </span>
            </div>
            {threat.fileName && (
              <div className="detection-timestamp">
                {threat.fileType === "video" ? "Video" : 
                 threat.fileType === "camera" ? "Live Camera" : "Image"}: {threat.fileName}
              </div>
            )}
          </div>
        </div>
      )}
    </div>
  );
}
