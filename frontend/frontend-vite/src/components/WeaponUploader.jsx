import React from "react";
import weaponIcon from "../assets/weapon_icon_glow.png";
import uploadFrame from "../assets/hologram_frame.png";

export default function WeaponUploader() {
  return (
    <div className="upload-card">
      <img
        src={weaponIcon}
        alt="weapon"
        style={{
          width: "30px",
          marginRight: "10px",
          filter: "drop-shadow(0 0 12px #00eaff)"
        }}
      />
      <span>Click to Upload Weapon Image</span>

      <img
        src={uploadFrame}
        alt="frame"
        style={{
          position: "absolute",
          width: "150%",
          opacity: 0.1,
          top: "-20px"
        }}
      />
    </div>
  );
}
