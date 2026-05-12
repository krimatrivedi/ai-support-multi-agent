import React from "react";

const PipelineView = ({ status }) => {
  const steps = [
    { id: "query", label: "User Query" },
    { id: "classifier", label: "Classifier" },
    { id: "retriever", label: "Retriever" },
    { id: "response", label: "Response" },
    { id: "escalation", label: "Escalation" }
  ];

  const containerStyle = {
    display: "flex",
    alignItems: "center",
    justifyContent: "space-between",
    padding: "20px 0",
    marginBottom: "20px",
    overflowX: "auto"
  };

  const stepStyle = (isActive) => ({
    display: "flex",
    flexDirection: "column",
    alignItems: "center",
    flex: 1,
    position: "relative",
    opacity: isActive ? 1 : 0.4,
    transition: "opacity 0.3s ease"
  });

  const circleStyle = (isActive) => ({
    width: "12px",
    height: "12px",
    borderRadius: "50%",
    backgroundColor: isActive ? "#007bff" : "#ccc",
    marginBottom: "8px",
    zIndex: 2
  });

  const labelStyle = {
    fontSize: "12px",
    fontWeight: "bold",
    color: "#666",
    textAlign: "center"
  };

  const lineStyle = {
    position: "absolute",
    top: "6px",
    left: "50%",
    width: "100%",
    height: "2px",
    backgroundColor: "#eee",
    zIndex: 1
  };

  return (
    <div style={containerStyle}>
      {steps.map((step, index) => (
        <div key={step.id} style={stepStyle(status[step.id])}>
          {index < steps.length - 1 && <div style={lineStyle} />}
          <div style={circleStyle(status[step.id])} />
          <div style={labelStyle}>{step.label}</div>
        </div>
      ))}
    </div>
  );
};

export default PipelineView;
