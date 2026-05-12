import React, { useState } from "react";
import { sendQuery } from "../services/api";
import PipelineView from "./PipelineView";

const Dashboard = () => {
  const [query, setQuery] = useState("");
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);
  const [pipelineStatus, setPipelineStatus] = useState({
    query: false,
    classifier: false,
    retriever: false,
    response: false,
    escalation: false
  });

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!query.trim()) return;

    setLoading(true);
    setResult(null);
    setError(null);
    setPipelineStatus({
      query: true,
      classifier: false,
      retriever: false,
      response: false,
      escalation: false
    });

    try {
      setTimeout(() => setPipelineStatus(prev => ({ ...prev, classifier: true })), 500);
      setTimeout(() => setPipelineStatus(prev => ({ ...prev, retriever: true })), 1000);
      setTimeout(() => setPipelineStatus(prev => ({ ...prev, response: true })), 1500);

      const data = await sendQuery(query);
      
      setPipelineStatus({
        query: true,
        classifier: true,
        retriever: true,
        response: true,
        escalation: true
      });
      setResult(data);
    } catch (err) {
      setError("Failed to process query. Please check if the backend is running.");
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const containerStyle = {
    maxWidth: "800px",
    margin: "40px auto",
    padding: "20px",
    fontFamily: "-apple-system, BlinkMacSystemFont, \"Segoe UI\", Roboto, Helvetica, Arial, sans-serif",
    color: "#333",
    backgroundColor: "#f9f9f9",
    borderRadius: "12px",
    boxShadow: "0 4px 6px rgba(0,0,0,0.05)"
  };

  const cardStyle = {
    backgroundColor: "#fff",
    padding: "24px",
    borderRadius: "8px",
    border: "1px solid #eee",
    marginBottom: "20px"
  };

  const inputStyle = {
    width: "100%",
    padding: "12px",
    fontSize: "16px",
    borderRadius: "6px",
    border: "1px solid #ddd",
    marginBottom: "12px",
    boxSizing: "border-box"
  };

  const buttonStyle = {
    backgroundColor: "#007bff",
    color: "#fff",
    padding: "12px 24px",
    fontSize: "16px",
    fontWeight: "bold",
    borderRadius: "6px",
    border: "none",
    cursor: loading ? "not-allowed" : "pointer",
    opacity: loading ? 0.7 : 1,
    width: "100%"
  };

  const sectionHeaderStyle = {
    fontSize: "14px",
    fontWeight: "bold",
    textTransform: "uppercase",
    color: "#666",
    marginBottom: "8px",
    borderBottom: "1px solid #eee",
    paddingBottom: "4px"
  };

  const contentStyle = {
    fontSize: "15px",
    lineHeight: "1.5",
    marginBottom: "16px",
    whiteSpace: "pre-wrap"
  };

  const getConfidenceColor = (score) => {
    if (score > 0.7) return "#28a745"; // Green
    if (score > 0.4) return "#ffc107"; // Yellow
    return "#d9534f"; // Red
  };

  return (
    <div style={containerStyle}>
      <h1 style={{ textAlign: "center", marginBottom: "30px", color: "#222" }}>
        AI Multi-Agent Customer Support System
      </h1>

      <div style={cardStyle}>
        <form onSubmit={handleSubmit}>
          <textarea
            style={inputStyle}
            rows="3"
            placeholder="Describe your issue or ask a question..."
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            disabled={loading}
          />
          <button type="submit" style={buttonStyle} disabled={loading}>
            {loading ? "Processing Pipeline..." : "Run Support Pipeline"}
          </button>
        </form>
      </div>

      {(loading || result) && (
        <div style={cardStyle}>
          <div style={sectionHeaderStyle}>Pipeline Status</div>
          <PipelineView status={pipelineStatus} />
        </div>
      )}

      {error && (
        <div style={{ ...cardStyle, backgroundColor: "#fff3f3", borderColor: "#ffccd0", color: "#d9534f" }}>
          {error}
        </div>
      )}

      {result && (
        <div style={cardStyle}>
          <div style={{ display: "flex", justifyContent: "space-between", alignItems: "flex-start", marginBottom: "24px" }}>
            <div>
              <div style={sectionHeaderStyle}>Ticket Category</div>
              <div style={{ fontSize: "18px", fontWeight: "500", textTransform: "capitalize" }}>
                {result.category}
              </div>
            </div>
            
            <div style={{ textAlign: "right" }}>
              <div style={sectionHeaderStyle}>Confidence Score</div>
              <div style={{ 
                fontSize: "24px", 
                fontWeight: "bold",
                color: getConfidenceColor(result.confidence)
              }}>
                {(result.confidence * 100).toFixed(0)}%
              </div>
            </div>
          </div>

          <div style={{ marginBottom: "24px" }}>
            <div style={{
              display: "inline-block",
              padding: "6px 16px",
              borderRadius: "20px",
              fontSize: "14px",
              fontWeight: "bold",
              backgroundColor: result.escalation ? "#fff3f3" : "#f0f9f0",
              color: result.escalation ? "#d9534f" : "#28a745",
              border: "1px solid " + (result.escalation ? "#ffccd0" : "#c3e6cb")
            }}>
              {result.escalation ? "Escalated — Low Confidence / Critical Issue" : "Handled Automatically"}
            </div>
          </div>

          <div style={{ marginBottom: "20px" }}>
            <div style={sectionHeaderStyle}>Knowledge Base Context</div>
            <div style={{ 
              ...contentStyle, 
              fontStyle: result.context ? "normal" : "italic", 
              color: result.context ? "#444" : "#888", 
              backgroundColor: "#f8f9fa", 
              padding: "12px", 
              borderRadius: "6px",
              borderLeft: "4px solid #dee2e6"
            }}>
              {result.context || "No relevant knowledge found in system. System will provide general troubleshooting and escalate."}
            </div>
          </div>

          <div>
            <div style={sectionHeaderStyle}>AI Support Response</div>
            <div style={{ ...contentStyle, fontSize: "16px", color: "#111", padding: "4px" }}>
              {result.response}
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default Dashboard;
