import React, { useState } from "react";
import WeaponUploader from "./components/WeaponUploader";
import FireUploader from "./components/FireUploader";

function App() {
  const [activeTab, setActiveTab] = useState("weapon");

  return (
    <div style={{ padding: "20px", fontFamily: "Arial" }}>
      <h1>AI Threat Detection Dashboard</h1>

      <div style={{ marginBottom: "20px" }}>
        <button onClick={() => setActiveTab("weapon")}>Weapon Detection</button>
        <button onClick={() => setActiveTab("fire")}>Fire/Smoke Detection</button>
      </div>

      {activeTab === "weapon" ? <WeaponUploader /> : <FireUploader />}
    </div>
  );
}

export default App;
