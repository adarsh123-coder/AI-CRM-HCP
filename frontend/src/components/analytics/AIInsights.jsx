import "./AIInsights.css";

import useDashboard from "../../hooks/useDashboard";

export default function AIInsights(){

    const {analytics}=useDashboard();

    if(!analytics)
        return null;

    const topProduct=
        analytics.top_products.length
            ? analytics.top_products[0].product
            : "N/A";

    return(

        <div className="crm-card">

            <div className="card-header">

                <h3>
                    🤖 AI Insights
                </h3>

            </div>

            <div className="insight-list">

                <div className="insight-card">

                    📈

                    Most discussed product

                    <strong>{topProduct}</strong>

                </div>

                <div className="insight-card">

                    😊

                    Positive Meetings

                    <strong>{analytics.positive}</strong>

                </div>

                <div className="insight-card">

                    📅

                    Follow Ups Pending

                    <strong>{analytics.followups}</strong>

                </div>

                <div className="insight-card">

                    👨‍⚕️

                    Total Doctors

                    <strong>{analytics.total_doctors}</strong>

                </div>

            </div>

        </div>

    );

}