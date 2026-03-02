import React, { useState, useRef } from "react";
import "../styles/ThreatInput.css";
import { FaExclamationTriangle, FaUpload, FaVideo, FaImage } from "react-icons/fa";
import { API_BASE_URL } from "../utils/api";

export default function ThreatInput({ onThreatSubmit }) {
  const [selectedFile, setSelectedFile] = useState(null);
  const [filePreview, setFilePreview] = useState(null);
  const [fileType, setFileType] = useState(null); // 'video' or 'image'
  const [isProcessing, setIsProcessing] = useState(false);
  const [progress, setProgress] = useState("");
  const fileInputRef = useRef(null);

  const handleFileSelect = (e) => {
    const file = e.target.files[0];
    if (file) {
      if (file.type.startsWith("video/")) {
        setSelectedFile(file);
        setFileType("video");
        const url = URL.createObjectURL(file);
        setFilePreview(url);
      } else if (file.type.startsWith("image/")) {
        setSelectedFile(file);
        setFileType("image");
        const url = URL.createObjectURL(file);
        setFilePreview(url);
      } else {
        alert("Please select a valid video or image file");
        e.target.value = "";
      }
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!selectedFile || isProcessing) return;

    setIsProcessing(true);
    setProgress(fileType === "video" ? "Uploading video..." : "Uploading image...");

    try {
      const formData = new FormData();
      const endpoint = fileType === "video" 
        ? `${API_BASE_URL}/threats/process-video`
        : `${API_BASE_URL}/threats/process-image`;
      
      formData.append(fileType === "video" ? "video" : "image", selectedFile);

      const response = await fetch(endpoint, {
        method: "POST",
        body: formData,
      });

      if (!response.ok) {
        throw new Error(`Failed to process ${fileType}`);
      }

      const data = await response.json();
      
      // Notify parent component with detection results
      if (onThreatSubmit) {
        onThreatSubmit({
          detections: data.detections || [],
          hasWeapon: data.has_weapon || false,
          hasFire: data.has_fire || false,
          hasThreats: data.has_threats || false,
          weaponDetections: data.weapon_detections || 0,
          fireDetections: data.fire_detections || 0,
          totalFrames: data.total_frames || 0,
          processedFrames: data.processed_frames || 0,
          timestamp: new Date().toISOString(),
          fileName: selectedFile.name,
          fileType: fileType,
        });
      }

      setProgress("Processing complete!");
      
      // Clear after a delay
      setTimeout(() => {
        setSelectedFile(null);
        setFilePreview(null);
        setFileType(null);
        setProgress("");
        if (fileInputRef.current) {
          fileInputRef.current.value = "";
        }
      }, 2000);

    } catch (error) {
      console.error(`Error processing ${fileType}:`, error);
      setProgress(`Error: Failed to process ${fileType}`);
      alert(`Failed to process ${fileType}. Please try again.`);
    } finally {
      setIsProcessing(false);
    }
  };

  const handleRemoveFile = () => {
    if (filePreview) {
      URL.revokeObjectURL(filePreview);
    }
    setSelectedFile(null);
    setFilePreview(null);
    setFileType(null);
    setProgress("");
    if (fileInputRef.current) {
      fileInputRef.current.value = "";
    }
  };

  return (
    <div className="threat-input-container">
      <div className="threat-input-header">
        <FaExclamationTriangle className="threat-icon" />
        <h3 className="panel-title">Threat Analysis</h3>
      </div>
      
      <form onSubmit={handleSubmit} className="threat-input-form">
        <div className="video-upload-area">
          <input
            ref={fileInputRef}
            type="file"
            accept="video/*,image/*"
            onChange={handleFileSelect}
            className="video-input"
            id="file-upload"
            disabled={isProcessing}
          />
          <label htmlFor="file-upload" className="video-upload-label">
            {selectedFile ? (
              <div className="video-selected">
                {fileType === "video" ? <FaVideo /> : <FaImage />}
                <span>{selectedFile.name}</span>
                <button
                  type="button"
                  onClick={handleRemoveFile}
                  className="remove-video-btn"
                  disabled={isProcessing}
                >
                  ×
                </button>
              </div>
            ) : (
              <div className="video-placeholder">
                <FaUpload />
                <span>Select Video or Image</span>
                <small>MP4, AVI, MOV, JPG, PNG, etc.</small>
              </div>
            )}
          </label>
          
          {filePreview && (
            fileType === "video" ? (
              <video
                src={filePreview}
                controls
                className="video-preview"
                muted
              />
            ) : (
              <img
                src={filePreview}
                alt="Preview"
                className="video-preview"
              />
            )
          )}
        </div>

        {progress && (
          <div className="processing-status">
            {progress}
          </div>
        )}
        
        <button
          type="submit"
          className="threat-submit-btn"
          disabled={!selectedFile || isProcessing}
        >
          <FaExclamationTriangle />
          {isProcessing 
            ? `Processing ${fileType === "video" ? "Video" : "Image"}...` 
            : `Analyze ${fileType === "video" ? "Video" : "Image"}`}
        </button>
      </form>
    </div>
  );
}

