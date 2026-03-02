import React from "react";
import alertIcon from "../assets/alert_holo.png";
import "../styles/dashboard.css";
import { useNavigate, useLocation } from "react-router-dom";

export default function Sidebar() {
  const navigate = useNavigate();
  const location = useLocation();

  const isActive = (path) => location.pathname === path;

  return (
    <aside className="sidebar">
      <div className="sidebar-brand">
        <img src={alertIcon} className="sidebar-logo" alt="alert" />
        <div className="sidebar-title">
          <div className="title-sub">Threat Detection System</div>
        </div>
      </div>

      <nav className="sidebar-nav">
        <button
          className={`nav-item ${isActive('/dashboard') ? 'active' : ''}`}
          onClick={() => navigate('/dashboard')}
        >
          Dashboard
        </button>
        <button
          className={`nav-item ${isActive('/threat-logs') ? 'active' : ''}`}
          onClick={() => navigate('/threat-logs')}
        >
          Threat Logs
        </button>
        <button
          className={`nav-item ${isActive('/settings') ? 'active' : ''}`}
          onClick={() => navigate('/settings')}
        >
          Settings
        </button>
      </nav>
    </aside>
  );
}
