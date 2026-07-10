import "./ProductChart.css";

import useDashboard from "../../hooks/useDashboard";

import {

Chart as ChartJS,

ArcElement,

Tooltip,

Legend

} from "chart.js";

import { Doughnut } from "react-chartjs-2";

ChartJS.register(

ArcElement,

Tooltip,

Legend

);

export default function ProductChart() {

const { analytics, loading } = useDashboard();

if (loading)

return (

<div className="crm-card">

Loading chart...

</div>

);

if (!analytics)

return (

<div className="crm-card">

No data available.

</div>

);

const data={

labels:analytics.top_products.map(

p=>p.product

),

datasets:[{

data:analytics.top_products.map(

p=>p.count

),

backgroundColor:[

"#2563eb",

"#22c55e",

"#f59e0b",

"#ef4444",

"#8b5cf6",

"#06b6d4"

]

}]

};

return(

<div className="crm-card">

<div className="card-header">

<h3>

Top Products

</h3>

</div>

<Doughnut

data={data}

/>

</div>

);

}