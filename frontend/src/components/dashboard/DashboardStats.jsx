import KPICard from "./KPICard";
import useDashboard from "../../hooks/useDashboard";

export default function DashboardStats() {
  const { analytics, loading } = useDashboard();

  if (loading) {
    return <p>Loading dashboard...</p>;
  }

  if (!analytics) {
    return <p>Unable to load dashboard.</p>;
  }

  return (
    <>
      <div
        style={{
          display: "grid",
          gridTemplateColumns: "repeat(4, 1fr)",
          gap: "16px",
          marginBottom: "24px",
        }}
      >
        <KPICard
          title="👨‍⚕️ Total Doctors"
          value={analytics.total_doctors}
          color="#2563eb"
        />

        <KPICard
          title="🤝 Total Meetings"
          value={analytics.total_interactions}
          color="#10b981"
        />

        <KPICard
          title="😊 Positive Meetings"
          value={analytics.positive}
          color="#22c55e"
        />

        <KPICard
          title="📅 Follow Ups"
          value={analytics.followups}
          color="#f59e0b"
        />
      </div>

      <div
        style={{
          background: "#fff",
          padding: 20,
          borderRadius: 12,
          boxShadow: "0 2px 8px rgba(0,0,0,.08)",
        }}
      >
        <h3 style={{ marginBottom: 16 }}>Recent Interactions</h3>

        <table
          style={{
            width: "100%",
            borderCollapse: "collapse",
          }}
        >
          <thead>
            <tr>
              <th align="left">Doctor</th>
              <th align="left">Date</th>
              <th align="left">Meeting</th>
              <th align="left">Topic</th>
              <th align="left">Sentiment</th>
            </tr>
          </thead>

          <tbody>
            {analytics.recent_interactions.map((item, index) => (
              <tr key={index}>
                <td>{item.doctor}</td>
                <td>{item.meeting_date}</td>
                <td>{item.meeting_type}</td>
                <td>{item.topics}</td>
                <td>{item.sentiment}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </>
  );
}