import "./SentimentChart.css";

import {
    Chart as ChartJS,
    ArcElement,
    Tooltip,
    Legend
} from "chart.js";

import { Pie } from "react-chartjs-2";

import useDashboard from "../../hooks/useDashboard";

ChartJS.register(
    ArcElement,
    Tooltip,
    Legend
);

export default function SentimentChart() {

    const { analytics, loading } = useDashboard();

    if (loading)
        return (
            <div className="crm-card">
                Loading...
            </div>
        );

    if (!analytics)
        return (
            <div className="crm-card">
                No sentiment data.
            </div>
        );

    const data = {
        labels: [
            "Positive",
            "Neutral",
            "Negative"
        ],
        datasets: [
            {
                data: [
                    analytics.positive,
                    analytics.neutral,
                    analytics.negative
                ],
                backgroundColor: [
                    "#22c55e",
                    "#f59e0b",
                    "#ef4444"
                ]
            }
        ]
    };

    return (

        <div className="crm-card">

            <div className="card-header">

                <h3>Meeting Sentiment</h3>

            </div>

            <Pie data={data} />

        </div>

    );

}