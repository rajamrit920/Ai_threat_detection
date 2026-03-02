import React, { useState, useRef, useEffect } from "react";
import { API_BASE_URL } from "../utils/api";

export default function CameraPanel({ onDetectionUpdate }) {
  const [isStreaming, setIsStreaming] = useState(false);
  const [detectionStatus, setDetectionStatus] = useState("idle"); // idle, detecting, threat_detected
  const [threatCount, setThreatCount] = useState(0);
  const [isProcessing, setIsProcessing] = useState(false);
  const videoRef = useRef(null);
  const streamRef = useRef(null);
  const canvasRef = useRef(null);
  const overlayRef = useRef(null); // Canvas for drawing bounding boxes
  const detectionIntervalRef = useRef(null);
  const frameCountRef = useRef(0);
  const isStreamingRef = useRef(false);

  const startCamera = async () => {
    try {
      const stream = await navigator.mediaDevices.getUserMedia({
        video: { width: 640, height: 480 }
      });

      if (videoRef.current) {
        videoRef.current.srcObject = stream;
        streamRef.current = stream;
        setIsStreaming(true);
        isStreamingRef.current = true;
        setDetectionStatus("detecting");
        frameCountRef.current = 0;

        // Force video to play
        videoRef.current.play().catch(err => {
          console.error("Error playing video:", err);
        });

        // Wait for video to be ready before starting detection
        const handleVideoReady = () => {
          console.log("Video ready, starting detection loop");
          if (videoRef.current && isStreamingRef.current && !detectionIntervalRef.current) {
            // Start periodic frame capture and detection after video is ready
            setTimeout(() => {
              if (isStreamingRef.current && !detectionIntervalRef.current) {
                startDetectionLoop();
              }
            }, 500); // Small delay to ensure video is playing
          }
        };

        // Check if video is already ready
        if (videoRef.current.readyState >= videoRef.current.HAVE_METADATA) {
          handleVideoReady();
        } else {
          videoRef.current.addEventListener('loadedmetadata', handleVideoReady, { once: true });
          videoRef.current.addEventListener('playing', handleVideoReady, { once: true });
          videoRef.current.addEventListener('canplay', handleVideoReady, { once: true });
        }

        // Fallback: start detection after a delay if events don't fire
        setTimeout(() => {
          if (isStreamingRef.current && !detectionIntervalRef.current && videoRef.current) {
            console.log("Fallback: starting detection loop");
            startDetectionLoop();
          }
        }, 2000);
      }
    } catch (error) {
      console.error("Error accessing camera:", error);
      setDetectionStatus("error");
      alert("Failed to access camera. Please check camera permissions.");
    }
  };

  const stopCamera = () => {
    console.log("Stopping camera and detection");

    // First, stop the detection loop immediately
    if (detectionIntervalRef.current) {
      clearInterval(detectionIntervalRef.current);
      detectionIntervalRef.current = null;
    }

    // Set streaming state to false immediately to prevent any new detections
    isStreamingRef.current = false;
    setIsStreaming(false);

    // Stop all video tracks
    if (streamRef.current) {
      streamRef.current.getTracks().forEach(track => {
        track.stop();
        console.log("Stopped track:", track.kind);
      });
      streamRef.current = null;
    }

    // Clear video source
    if (videoRef.current) {
      videoRef.current.srcObject = null;
    }

    // Clear overlay
    if (overlayRef.current) {
      const ctx = overlayRef.current.getContext("2d");
      ctx.clearRect(0, 0, overlayRef.current.width, overlayRef.current.height);
    }

    // Reset state
    setDetectionStatus("idle");
    setThreatCount(0);
    frameCountRef.current = 0;
    setIsProcessing(false);

    // Clear detection results in parent component
    if (onDetectionUpdate) {
      onDetectionUpdate(null);
    }
  };

  useEffect(() => {
    return () => {
      stopCamera();
    };
  }, []);

  // Cleanup on unmount
  useEffect(() => {
    return () => {
      if (detectionIntervalRef.current) {
        clearInterval(detectionIntervalRef.current);
      }
    };
  }, []);

  const captureFrame = () => {
    // Only capture if camera is actually streaming
    if (!isStreamingRef.current || !isStreaming) {
      return null;
    }

    if (videoRef.current && canvasRef.current &&
      videoRef.current.readyState === videoRef.current.HAVE_ENOUGH_DATA &&
      videoRef.current.srcObject !== null) {
      const video = videoRef.current;
      const canvas = canvasRef.current;
      const ctx = canvas.getContext("2d");

      canvas.width = video.videoWidth;
      canvas.height = video.videoHeight;
      ctx.drawImage(video, 0, 0);

      return canvas.toDataURL("image/jpeg");
    }
    return null;
  };

  const drawDetections = (detections) => {
    if (!overlayRef.current || !videoRef.current) return;

    const canvas = overlayRef.current;
    const ctx = canvas.getContext("2d");
    const video = videoRef.current;

    // Match canvas size to video size
    canvas.width = video.videoWidth;
    canvas.height = video.videoHeight;

    // Clear previous drawings
    ctx.clearRect(0, 0, canvas.width, canvas.height);

    detections.forEach(det => {
      const { x1, y1, x2, y2, class_name, confidence, threat_type } = det;

      // Choose color based on threat type
      let color = "#00ff00"; // default green
      if (threat_type === "weapon") color = "#ff0000"; // red for weapons
      else if (threat_type === "fire_smoke") {
        if (class_name?.toLowerCase().includes("fire")) color = "#ff4500"; // orangered for fire
        else color = "#ffa500"; // orange for smoke
      }

      // Draw Box
      ctx.strokeStyle = color;
      ctx.lineWidth = 3;
      ctx.strokeRect(x1, y1, x2 - x1, y2 - y1);

      // Draw Label Background
      ctx.fillStyle = color;
      const text = `${class_name} ${(confidence * 100).toFixed(0)}%`;
      const textMetrics = ctx.measureText(text);
      const textHeight = 16;
      ctx.fillRect(x1, y1 - textHeight - 4, textMetrics.width + 8, textHeight + 4);

      // Draw Label Text
      ctx.fillStyle = "#ffffff";
      ctx.font = "bold 14px Arial";
      ctx.fillText(text, x1 + 4, y1 - 4);
    });
  };

  const sendFrameForDetection = async (imageData) => {
    // CRITICAL: Only process if camera is actually streaming
    if (!isStreamingRef.current || !isStreaming) {
      console.log("Skipping detection - camera is not streaming");
      return;
    }

    if (isProcessing) return; // Skip if already processing

    try {
      setIsProcessing(true);

      // Double-check camera is still streaming before sending
      if (!isStreamingRef.current || !isStreaming) {
        console.log("Camera stopped during processing, aborting detection");
        return;
      }

      // Convert data URL to blob
      const response = await fetch(imageData);
      const blob = await response.blob();

      // Create FormData
      const formData = new FormData();
      formData.append("file", blob, "frame.jpg");

      // Send to real-time detection endpoint (detects both weapons and fire)
      const detectResponse = await fetch(`${API_BASE_URL}/detect/realtime`, {
        method: "POST",
        body: formData,
      });

      if (!detectResponse.ok) {
        throw new Error("Detection failed");
      }

      const detectionData = await detectResponse.json();

      // Final check: Only update if camera is still streaming
      if (!isStreamingRef.current || !isStreaming) {
        console.log("Camera stopped after detection, ignoring results");
        return;
      }

      const allDetections = detectionData.boxes || [];
      const hasWeapon = detectionData.has_weapon || false;
      const hasFire = detectionData.has_fire || false;
      const hasThreats = detectionData.has_threats || false;

      // Draw detections on overlay
      drawDetections(allDetections);

      // Update threat count
      const totalThreats = allDetections.length;
      setThreatCount(totalThreats);

      if (hasThreats) {
        setDetectionStatus("threat_detected");
      } else {
        setDetectionStatus("detecting");
      }

      // Send detection results to parent component
      if (onDetectionUpdate && isStreamingRef.current) {
        onDetectionUpdate({
          detections: allDetections,
          hasWeapon: hasWeapon,
          hasFire: hasFire,
          hasThreats: hasThreats,
          weaponDetections: detectionData.weapon_boxes?.length || 0,
          fireDetections: detectionData.fire_boxes?.length || 0,
          totalFrames: 1,
          processedFrames: 1,
          timestamp: new Date().toISOString(),
          fileName: "Live Camera Feed",
          fileType: "camera",
          frameNumber: frameCountRef.current,
        });
      }

    } catch (error) {
      console.error("Error detecting threats:", error);
      // Only update status if camera is still streaming
      if (isStreamingRef.current && isStreaming) {
        setDetectionStatus("detecting");
      }
    } finally {
      setIsProcessing(false);
    }
  };

  const startDetectionLoop = () => {
    // Clear any existing interval
    if (detectionIntervalRef.current) {
      clearInterval(detectionIntervalRef.current);
      detectionIntervalRef.current = null;
    }

    // Only start if camera is actually streaming
    if (!isStreamingRef.current || !isStreaming) {
      console.log("Cannot start detection loop - camera is not streaming");
      return;
    }

    console.log("Starting detection loop");

    // Capture and analyze frames every 2 seconds (0.5 fps for real-time)
    detectionIntervalRef.current = setInterval(() => {
      // Multiple checks to ensure camera is still streaming
      if (!isStreamingRef.current || !isStreaming) {
        console.log("Stopping detection loop - camera is not streaming");
        if (detectionIntervalRef.current) {
          clearInterval(detectionIntervalRef.current);
          detectionIntervalRef.current = null;
        }
        return;
      }

      if (videoRef.current &&
        videoRef.current.readyState >= videoRef.current.HAVE_CURRENT_DATA &&
        videoRef.current.srcObject !== null &&
        isStreamingRef.current &&
        isStreaming) {
        const frameData = captureFrame();
        if (frameData) {
          frameCountRef.current++;
          sendFrameForDetection(frameData);
        }
      }
    }, 2000); // Every 2 seconds
  };

  return (
    <div className="camera-panel">
      <div className="camera-header">
        <div className="camera-status">
          <span className={`status-indicator ${detectionStatus}`}></span>
          <span className="status-text">
            {detectionStatus === "idle" && "Camera Offline"}
            {detectionStatus === "detecting" && "Monitoring"}
            {detectionStatus === "threat_detected" && "Threat Detected!"}
            {detectionStatus === "error" && "Camera Error"}
          </span>
        </div>
        {detectionStatus === "threat_detected" && (
          <div className="threat-badge">{threatCount} Threat(s)</div>
        )}
      </div>

      <div className="camera-viewport">
        <video
          ref={videoRef}
          autoPlay
          playsInline
          muted
          className="camera-video"
          style={{
            display: isStreaming ? 'block' : 'none',
            width: '100%',
            height: '100%',
            objectFit: 'cover'
          }}
          onLoadedMetadata={() => {
            console.log("Video metadata loaded");
            if (videoRef.current) {
              videoRef.current.play().catch(err => console.error("Play error:", err));
            }
          }}
          onPlay={() => {
            console.log("Video is playing");
          }}
          onError={(e) => {
            console.error("Video error:", e);
          }}
        />

        {/* Overlay Canvas for Bounding Boxes */}
        <canvas
          ref={overlayRef}
          className="camera-overlay-canvas"
          style={{
            position: 'absolute',
            top: 0,
            left: 0,
            width: '100%',
            height: '100%',
            pointerEvents: 'none',
            display: isStreaming ? 'block' : 'none'
          }}
        />

        <canvas ref={canvasRef} style={{ display: "none" }} />
        {isStreaming && (
          <div className="camera-overlay">
            <div className="scan-line"></div>
          </div>
        )}
        {!isStreaming && (
          <div className="camera-placeholder">
            <div className="camera-icon">📹</div>
            <p>Camera not active</p>
            <p className="camera-hint">Click "Start Detection" to begin monitoring</p>
          </div>
        )}
      </div>

      <div className="camera-controls">
        {!isStreaming ? (
          <button
            className="camera-btn start-btn"
            onClick={startCamera}
            disabled={isProcessing}
          >
            <span>▶</span> Start Detection
          </button>
        ) : (
          <button
            className="camera-btn stop-btn"
            onClick={stopCamera}
            disabled={isProcessing}
          >
            <span>⏹</span> Stop Detection
          </button>
        )}
        {isProcessing && (
          <div className="processing-indicator">
            <span className="processing-spinner"></span>
            Analyzing frame...
          </div>
        )}
      </div>

      <div className="camera-stats">
        <div className="stat-item">
          <div className="stat-value">{threatCount}</div>
          <div className="stat-label">Threats Detected</div>
        </div>
        <div className="stat-item">
          <div className="stat-value">{isStreaming ? "ON" : "OFF"}</div>
          <div className="stat-label">Camera Status</div>
        </div>
      </div>
    </div>
  );
}
