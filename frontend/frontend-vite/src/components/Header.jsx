import React from "react";
import "../styles/dashboard.css";

export default function Header() {
  return (
    <header className="hdr">
      <div className="hdr-left">
        <div className="logo-badge">⚠️</div>
        <h1 className="hdr-title">AI Threat Detection System</h1>
      </div>
      <div className="hdr-right">
        <div className="hdr-sub">Tactical Command • Prototype</div>
      </div>
    </header>
  );
}
