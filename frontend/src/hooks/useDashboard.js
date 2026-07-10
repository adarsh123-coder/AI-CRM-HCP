import { useEffect, useState } from "react";
import axios from "axios";

const API =
  import.meta.env.VITE_API_BASE_URL ||
  "http://localhost:8000";

export default function useDashboard() {
  const [analytics, setAnalytics] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadDashboard();
  }, []);

  async function loadDashboard() {
    try {
      const res = await axios.get(`${API}/analytics/dashboard`);
      setAnalytics(res.data);
    } catch (err) {
      console.error("Dashboard Error:", err);
    } finally {
      setLoading(false);
    }
  }

  return {
    analytics,
    loading,
    refresh: loadDashboard,
  };
}