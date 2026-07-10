import { useEffect, useRef, useState } from "react";

import Header from "../components/layout/Header";
import KPICards from "../components/kpi/KPICards";
import InteractionForm from "../components/forms/InteractionForm";
import ChatPanel from "../components/chat/ChatPanel";
import ProductChart from "../components/analytics/ProductChart";
import SentimentChart from "../components/analytics/SentimentChart";
import AIInsights from "../components/analytics/AIInsights";
import RecentInteractions from "../components/history/RecentInteractions";

export default function Dashboard() {

  const interactionRef = useRef(null);

  const [panelHeight, setPanelHeight] = useState(700);

  useEffect(() => {

    const updateHeight = () => {

      if (interactionRef.current) {

        setPanelHeight(
          interactionRef.current.offsetHeight
        );

      }

    };

    updateHeight();

    window.addEventListener("resize", updateHeight);

    const observer = new ResizeObserver(updateHeight);

    if (interactionRef.current) {

      observer.observe(interactionRef.current);

    }

    return () => {

      observer.disconnect();

      window.removeEventListener(
        "resize",
        updateHeight
      );

    };

  }, []);

  return (

    <div className="dashboard">

      <Header />

      <KPICards />

      <div className="crm-main">

        <div ref={interactionRef}>

          <InteractionForm />

        </div>

        <ChatPanel height={panelHeight} />

      </div>

      <RecentInteractions />

      <div className="analytics-grid">

        <ProductChart />

        <SentimentChart />

      </div>

      <AIInsights />

    </div>

  );

}