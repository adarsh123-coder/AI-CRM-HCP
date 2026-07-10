import { FiUsers, FiCalendar, FiSmile, FiClock } from "react-icons/fi";

import KPICard from "./KPICard";

import useDashboard from "../../hooks/useDashboard";

export default function KPICards() {

  const { analytics } = useDashboard();

  if (!analytics) return null;

  return (

    <div className="kpi-grid">

      <KPICard
        title="Doctors"
        value={analytics.total_doctors}
        icon={<FiUsers />}
        color="#2563eb"
      />

      <KPICard
        title="Meetings"
        value={analytics.total_interactions}
        icon={<FiCalendar />}
        color="#10b981"
      />

      <KPICard
        title="Positive"
        value={analytics.positive}
        icon={<FiSmile />}
        color="#22c55e"
      />

      <KPICard
        title="Follow Ups"
        value={analytics.followups}
        icon={<FiClock />}
        color="#f59e0b"
      />

    </div>

  );

}