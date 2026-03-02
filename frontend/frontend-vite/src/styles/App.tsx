import { BrowserRouter, Routes, Route } from "react-router-dom";
import Sidebar from "./components/Sidebar";
import Dashboard from "./pages/Dashboard";
import WeaponDetection from "./pages/WeaponDetection";
import FireDetection from "./pages/FireDetection";
import "./styles/global.css";

export default function App() {
  return (
    <BrowserRouter>
      <Sidebar />
      <div style={{ marginLeft: "260px", padding: "20px" }}>
        <Routes>
          <Route path="/" element={<Dashboard />} />
          <Route path="/weapon" element={<WeaponDetection />} />
          <Route path="/fire" element={<FireDetection />} />
        </Routes>
      </div>
    </BrowserRouter>
  );
}
