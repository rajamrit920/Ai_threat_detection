import React from "react";
import fireIcon from "../assets/fire_icon_glow.png";

export default function FireUploader() {
  return (
    <div className="upload-card">
      <img
        src={fireIcon}
        alt="fire"
        style={{
          width: "30px",
          marginRight: "10px",
          filter: "drop-shadow(0 0 12px #ff4500)"
        }}
      />
      <span>Click to Upload Fire/Smoke Image</span>
    </div>
  );
}
