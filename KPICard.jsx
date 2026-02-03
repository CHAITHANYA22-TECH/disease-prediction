export default function KPICard({ title, value }) {
  return (
    <div
      style={{
        backgroundColor: "#ffffff",
        padding: "20px",
        width: "200px",
        borderRadius: "8px",
        boxShadow: "0 0 10px rgba(0,0,0,0.1)"
      }}
    >
      <p style={{ color: "#666", marginBottom: "10px" }}>{title}</p>
      <h2 style={{ fontSize: "28px", margin: 0 }}>{value}</h2>
    </div>
  );
}
