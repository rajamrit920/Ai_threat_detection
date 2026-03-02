import React from "react";
import Sidebar from "../components/Sidebar";
import "../styles/LLMHistory.css";
import { FaRobot, FaUser, FaHistory } from "react-icons/fa";

// Mock Data
const MOCK_HISTORY = [
    {
        id: 1,
        timestamp: "2025-12-03 22:45:12",
        question: "Explain the anomaly detected in Sector 4.",
        answer: "Analysis indicates a 92% probability of unauthorized access. The heat signature matches human movement patterns, but no ID badge was detected by the local scanner. Recommended action: Deploy security drone to Sector 4 immediately.",
        tags: ["HIGH PRIORITY", "UNAUTHORIZED ACCESS"]
    },
    {
        id: 2,
        timestamp: "2025-12-03 20:15:30",
        question: "What is the current status of the perimeter fence?",
        answer: "Perimeter sensors are operating at nominal efficiency. However, a minor fluctuation was detected in Zone B-7 due to weather interference. No breach detected.",
        tags: ["INFO", "SYSTEM STATUS"]
    },
    {
        id: 3,
        timestamp: "2025-12-03 18:30:05",
        question: "Analyze the object left near the main entrance.",
        answer: "Object analysis complete. Visual recognition identifies it as a standard delivery package. Thermal scan is negative for hazardous materials. Confidence level: 88%.",
        tags: ["MEDIUM", "OBJECT ANALYSIS"]
    },
    {
        id: 4,
        timestamp: "2025-12-03 14:10:22",
        question: "Report on camera 3 downtime.",
        answer: "Camera 3 experienced a 45-second signal loss due to a network packet surge. Connection has been automatically restored and is now stable.",
        tags: ["INFO", "NETWORK"]
    },
    {
        id: 5,
        timestamp: "2025-12-03 09:05:11",
        question: "Identify the vehicle at the north gate.",
        answer: "Vehicle identified as a delivery truck for 'TechLogistics'. License plate matches scheduled delivery manifest. Access granted.",
        tags: ["INFO", "ACCESS CONTROL"]
    }
];

export default function LLMHistory() {
    return (
        <div className="tactical-root">
            <Sidebar />

            <main className="history-container" style={{ gridColumn: "2 / 4" }}>
                <div className="history-header">
                    <FaHistory size={28} color="#3be2ff" />
                    <div>
                        <div className="history-title">Mission Log Analysis</div>
                        <div className="history-subtitle">Archived AI Threat Explanations</div>
                    </div>
                </div>

                <div className="history-list">
                    {MOCK_HISTORY.map((item, index) => (
                        <div
                            key={item.id}
                            className="history-card"
                            style={{ animationDelay: `${index * 0.1}s` }}
                        >
                            <div className="history-timestamp">{item.timestamp}</div>

                            <div className="history-question">
                                <div className="user-avatar">
                                    <FaUser />
                                </div>
                                <div className="question-content">
                                    {item.question}
                                </div>
                            </div>

                            <div className="history-answer">
                                <div className="ai-avatar">
                                    <FaRobot />
                                </div>
                                <div className="answer-content">
                                    <p>{item.answer}</p>
                                    <div className="tags-row">
                                        {item.tags.map(tag => (
                                            <span key={tag} className={`threat-tag ${getTagClass(tag)}`}>
                                                {tag}
                                            </span>
                                        ))}
                                    </div>
                                </div>
                            </div>
                        </div>
                    ))}
                </div>
            </main>
        </div>
    );
}

function getTagClass(tag) {
    if (tag.includes("HIGH") || tag.includes("UNAUTHORIZED")) return "tag-high";
    if (tag.includes("MEDIUM") || tag.includes("OBJECT")) return "tag-medium";
    return "tag-info";
}
