import React, { useState } from "react";
import Sidebar from "../components/Sidebar";
import "../styles/Settings.css";
import { FaCog, FaBell, FaDatabase, FaDesktop, FaShieldAlt } from "react-icons/fa";

export default function Settings() {
    const [settings, setSettings] = useState({
        darkMode: true,
        notifications: true,
        autoScan: false,
        saveLogs: true,
        highContrast: false,
        soundEffects: true
    });

    const handleToggle = (key) => {
        setSettings(prev => ({
            ...prev,
            [key]: !prev[key]
        }));
    };

    return (
        <div className="tactical-root">
            <Sidebar />

            <main className="settings-container" style={{ gridColumn: "2 / 4" }}>
                <div className="settings-header">
                    <FaCog size={28} color="#3be2ff" />
                    <div className="settings-title">System Configuration</div>
                </div>

                <div className="settings-grid">
                    {/* Display Settings */}
                    <div className="settings-panel" style={{ animationDelay: '0.1s' }}>
                        <div className="panel-header">
                            <h3><FaDesktop style={{ marginRight: '10px' }} /> Display & Interface</h3>
                        </div>

                        <div className="setting-item">
                            <div className="setting-info">
                                <span className="setting-label">Dark Mode</span>
                                <span className="setting-desc">Enable tactical dark theme</span>
                            </div>
                            <label className="toggle-switch">
                                <input
                                    type="checkbox"
                                    className="toggle-input"
                                    checked={settings.darkMode}
                                    onChange={() => handleToggle('darkMode')}
                                />
                                <span className="toggle-slider"></span>
                            </label>
                        </div>

                        <div className="setting-item">
                            <div className="setting-info">
                                <span className="setting-label">High Contrast</span>
                                <span className="setting-desc">Increase visibility for low light</span>
                            </div>
                            <label className="toggle-switch">
                                <input
                                    type="checkbox"
                                    className="toggle-input"
                                    checked={settings.highContrast}
                                    onChange={() => handleToggle('highContrast')}
                                />
                                <span className="toggle-slider"></span>
                            </label>
                        </div>
                    </div>

                    {/* System Settings */}
                    <div className="settings-panel" style={{ animationDelay: '0.2s' }}>
                        <div className="panel-header">
                            <h3><FaShieldAlt style={{ marginRight: '10px' }} /> System Operations</h3>
                        </div>

                        <div className="setting-item">
                            <div className="setting-info">
                                <span className="setting-label">Auto-Scan Timer</span>
                                <span className="setting-desc">Automatically scan every 60s</span>
                            </div>
                            <label className="toggle-switch">
                                <input
                                    type="checkbox"
                                    className="toggle-input"
                                    checked={settings.autoScan}
                                    onChange={() => handleToggle('autoScan')}
                                />
                                <span className="toggle-slider"></span>
                            </label>
                        </div>

                        <div className="setting-item">
                            <div className="setting-info">
                                <span className="setting-label">Save Logs to DB</span>
                                <span className="setting-desc">Archive all threat detections</span>
                            </div>
                            <label className="toggle-switch">
                                <input
                                    type="checkbox"
                                    className="toggle-input"
                                    checked={settings.saveLogs}
                                    onChange={() => handleToggle('saveLogs')}
                                />
                                <span className="toggle-slider"></span>
                            </label>
                        </div>
                    </div>

                    {/* Notification Settings */}
                    <div className="settings-panel" style={{ animationDelay: '0.3s' }}>
                        <div className="panel-header">
                            <h3><FaBell style={{ marginRight: '10px' }} /> Alerts & Sounds</h3>
                        </div>

                        <div className="setting-item">
                            <div className="setting-info">
                                <span className="setting-label">Notification Sound</span>
                                <span className="setting-desc">Play alert on threat detection</span>
                            </div>
                            <label className="toggle-switch">
                                <input
                                    type="checkbox"
                                    className="toggle-input"
                                    checked={settings.soundEffects}
                                    onChange={() => handleToggle('soundEffects')}
                                />
                                <span className="toggle-slider"></span>
                            </label>
                        </div>
                    </div>

                    {/* Danger Zone */}
                    <div className="settings-panel danger-zone" style={{ animationDelay: '0.4s' }}>
                        <div className="panel-header">
                            <h3><FaDatabase style={{ marginRight: '10px' }} /> Data Management</h3>
                        </div>

                        <div style={{ padding: '10px 0' }}>
                            <p className="setting-desc" style={{ marginBottom: '16px' }}>
                                Permanently delete all archived threat logs and system history.
                                This action cannot be undone.
                            </p>
                            <button className="danger-btn">
                                Purge All System Logs
                            </button>
                        </div>
                    </div>
                </div>
            </main>
        </div>
    );
}
