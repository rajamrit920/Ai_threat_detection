import React from "react";
import { BrowserRouter, Routes, Route } from "react-router-dom";

import LoginPage from "./pages/LoginPage";
import HomeDashboard from "./pages/HomeDashboard";
import ThreatLogs from "./pages/ThreatLogs";
import LLMHistory from "./pages/LLMHistory";
import Settings from "./pages/Settings";

function App() {
  return (
    <BrowserRouter>
      <Routes>

        {/* LOGIN PAGE */}
        <Route path="/" element={<LoginPage />} />

        {/* DASHBOARD PAGE */}
        <Route path="/dashboard" element={<HomeDashboard />} />

        {/* THREAT LOGS PAGE */}
        <Route path="/threat-logs" element={<ThreatLogs />} />

        {/* LLM HISTORY PAGE */}
        <Route path="/llm-history" element={<LLMHistory />} />

        {/* SETTINGS PAGE */}
        <Route path="/settings" element={<Settings />} />

      </Routes>
    </BrowserRouter>
  );
}

export default App;
