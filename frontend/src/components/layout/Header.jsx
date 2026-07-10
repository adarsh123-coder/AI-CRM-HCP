import "./Header.css";

import { FiBell, FiUser, FiMoon, FiSun } from "react-icons/fi";
import { useEffect, useState } from "react";

export default function Header() {

  const [dark, setDark] = useState(() => {
    return localStorage.getItem("theme") === "dark";
  });

  useEffect(() => {

    document.documentElement.setAttribute(
      "data-theme",
      dark ? "dark" : "light"
    );

    localStorage.setItem(
      "theme",
      dark ? "dark" : "light"
    );

  }, [dark]);

  return (

    <header className="crm-header">

      <div>

        <h1>AI CRM HCP Assistant</h1>

        <p>AI Powered Healthcare CRM using LangGraph + Groq</p>

      </div>

      <div className="header-right">

        <button
          className="notification-btn"
          onClick={() => setDark(!dark)}
          title="Toggle Theme"
        >
          {dark ? <FiSun size={18}/> : <FiMoon size={18}/>}
        </button>

        <button className="notification-btn">
          <FiBell size={18}/>
        </button>

        <div className="profile">

          <div className="avatar">
            <FiUser/>
          </div>

          <div>

            <h4>Medical Representative</h4>

            <span>AI CRM</span>

          </div>

        </div>

      </div>

    </header>

  );
}