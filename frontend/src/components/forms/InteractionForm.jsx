import "./InteractionForm.css";
import { useSelector } from "react-redux";

export default function InteractionForm() {
  const form = useSelector((state) => state.interaction.form);

  return (
    <div className="crm-card">
      <div className="card-header">
        <h3>📝 Interaction Details</h3>
        <span className="ai-badge">AI Controlled</span>
      </div>

      <div className="interaction-grid">

        {/* Row 1 */}

        <div className="field">
          <label>Doctor Name</label>
          <input
            value={form.doctor_name || ""}
            placeholder="AI will fill Doctor Name"
            readOnly
          />
        </div>

        <div className="field">
          <label>Meeting Type</label>
          <input
            value={form.meeting_type || ""}
            placeholder="AI will fill Meeting Type"
            readOnly
          />
        </div>

        {/* Row 2 */}

        <div className="field">
          <label>Meeting Date</label>
          <input
            value={form.meeting_date || ""}
            placeholder="AI will fill Meeting Date"
            readOnly
          />
        </div>

        <div className="field">
          <label>Meeting Time</label>
          <input
            value={form.meeting_time || ""}
            placeholder="AI will fill Meeting Time"
            readOnly
          />
        </div>

        {/* Row 3 */}

        <div className="field">
          <label>Topics Discussed</label>
          <textarea
            value={form.topics || ""}
            placeholder="AI will fill Topics"
            readOnly
          />
        </div>

        <div className="field">
          <label>Materials Shared</label>
          <textarea
            value={form.materials_shared || ""}
            placeholder="AI will fill Materials Shared"
            readOnly
          />
        </div>

        {/* Row 4 */}

        <div className="field full">
          <label>Sentiment</label>

          <div className="sentiment-row">

            <span
              className={`sentiment-pill ${
                form.sentiment === "Positive"
                  ? "positive active"
                  : ""
              }`}
            >
              😊 Positive
            </span>

            <span
              className={`sentiment-pill ${
                form.sentiment === "Neutral"
                  ? "neutral active"
                  : ""
              }`}
            >
              😐 Neutral
            </span>

            <span
              className={`sentiment-pill ${
                form.sentiment === "Negative"
                  ? "negative active"
                  : ""
              }`}
            >
              😞 Negative
            </span>

          </div>
        </div>

        {/* Row 5 */}

        <div className="field full">
          <label>Summary</label>

          <textarea
            value={form.summary || ""}
            placeholder="AI will generate summary"
            readOnly
          />

        </div>

        {/* Row 6 */}

        <div className="field full">
          <label>Follow Up</label>

          <textarea
            value={form.follow_up || ""}
            placeholder="AI will generate follow-up"
            readOnly
          />

        </div>

      </div>
    </div>
  );
}