import "./KPICards.css";

export default function KPICard({
    title,
    value,
    icon
}){

return(

<div className="kpi-card">

<div className="kpi-icon">

{icon}

</div>

<div>

<p>

{title}

</p>

<h2>

{value}

</h2>

</div>

</div>

);

}