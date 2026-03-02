import React, { useState } from "react";
import "../styles/login.css";
import alertIcon from "../assets/alert_holo.png";
import { useNavigate } from "react-router-dom";

export default function LoginPage() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState("");
  const navigate = useNavigate();

  function handleLogin(e) {
    e.preventDefault();
    setError("");
    setIsLoading(true);

    // Simulate authentication delay
    setTimeout(() => {
      if (email === "admin" && password === "admin") {
        navigate("/dashboard");
      } else {
        setError("Invalid credentials. Please try again.");
        setIsLoading(false);
      }
    }, 1000);
  }

  return (
    <div className="login-wrapper">
      <div className="login-bg-overlay"></div>

      <div className="login-card glass">
        <div className="login-icon-wrapper">
          <img src={alertIcon} className="login-icon" alt="alert" />
        </div>

        <p className="login-subtitle">Threat Detection System</p>
        <p className="login-tagline">Tactical Access Portal</p>

        <form onSubmit={handleLogin}>
          <div className="input-group">
            <input
              type="text"
              placeholder="Email / Username"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              className="login-input"
              disabled={isLoading}
              required
            />
          </div>

          <div className="input-group">
            <input
              type="password"
              placeholder="Password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              className="login-input"
              disabled={isLoading}
              required
            />
          </div>

          {error && (
            <div className="error-message">
              <span className="error-icon">⚠</span>
              {error}
            </div>
          )}

          <button className="login-btn" type="submit" disabled={isLoading}>
            {isLoading ? (
              <>
                <span className="login-spinner"></span>
                AUTHENTICATING...
              </>
            ) : (
              "LOGIN"
            )}
          </button>
        </form>

        <p className="login-footer">© 2025 Tactical AI Surveillance</p>
      </div>
    </div>
  );
}
