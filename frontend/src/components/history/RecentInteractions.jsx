import "./RecentInteractions.css";
import useDashboard from "../../hooks/useDashboard";

export default function RecentInteractions() {
  const { analytics, loading } = useDashboard();

  if (loading)
    return (
      <div className="crm-card">
        Loading recent interactions...
      </div>
    );

  if (!analytics)
    return (
      <div className="crm-card">
        No interactions found.
      </div>
    );

  return (
    <div className="crm-card">

      <div className="card-header">
        <h3>Recent Interactions</h3>
      </div>

      <table className="recent-table">

        <thead>

          <tr>
            <th>Doctor</th>
            <th>Date</th>
            <th>Meeting</th>
            <th>Topic</th>
            <th>Sentiment</th>
          </tr>

        </thead>

        <tbody>

          {analytics.recent_interactions.map((item, index) => (

            <tr key={index}>

              <td>{item.doctor}</td>

              <td>{item.meeting_date}</td>

              <td>{item.meeting_type}</td>

              <td>{item.topics}</td>

              <td>

                <span className={`badge ${item.sentiment.toLowerCase()}`}>

                  {item.sentiment}

                </span>

              </td>

            </tr>

          ))}

        </tbody>

      </table>

    </div>
  );
}