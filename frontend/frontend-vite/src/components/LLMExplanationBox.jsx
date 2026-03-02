import React, { useState } from "react";

export default function LLMExplanationBox() {
  const [text, setText] = useState("");
  const [isLoading, setIsLoading] = useState(false);

  const handleExplain = () => {
    if (!text.trim()) return;
    setIsLoading(true);
    // Simulate API call
    setTimeout(() => setIsLoading(false), 2000);
  };

  return (
    <div className="llm-box">
      <textarea
        className="llm-input"
        placeholder="Paste detection JSON or ask: 'Explain the last detection'..."
        value={text}
        onChange={(e) => setText(e.target.value)}
        maxLength={1000}
      />
      <div className="llm-footer">
        <div className="char-counter">{text.length} / 1000</div>
        <div className="llm-actions">
          <button
            className="btn-explain"
            onClick={handleExplain}
            disabled={!text.trim() || isLoading}
          >
            {isLoading ? (
              <>
                <span className="spinner"></span>
                Analyzing...
              </>
            ) : (
              "Explain"
            )}
          </button>
          <button
            className="btn-clear"
            onClick={() => setText("")}
            disabled={!text.trim()}
          >
            Clear
          </button>
        </div>
      </div>
    </div>
  );
}

