import KPICard from "../components/KPICard";

export default function Dashboard() {
  return (
    <div style={{ padding: "20px" }}>
      <h1 style={{ fontSize: "24px", marginBottom: "20px" }}>
        AI-Based Disease Prediction Dashboard
      </h1>

      <div style={{ display: "flex", gap: "20px" }}>
        <KPICard title="High Risk Districts" value="3" />
        <KPICard title="Active Alerts" value="2" />
        <KPICard title="Overall Risk Level" value="MODERATE" />
      </div>

      <div
        style={{
          marginTop: "30px",
          padding: "20px",
          backgroundColor: "#ffffff",
          borderRadius: "8px",
          boxShadow: "0 0 10px rgba(0,0,0,0.1)"
        }}
      >
        <h2>Disease Trend Analysis</h2>
        <p>Seasonal increase observed during monsoon period.</p>
      </div>
    </div>
  );
}
