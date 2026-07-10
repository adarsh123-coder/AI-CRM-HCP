# AI-CRM-HCP — AI-First Interaction Logging for Pharma Sales Reps
 
> A CRM screen for logging Healthcare Professional (HCP) interactions where the form is **never typed into directly** — it's populated entirely by a LangGraph agent that interprets natural-language chat messages and calls the right tool.
 
![React](https://img.shields.io/badge/React-18-61DAFB?logo=react&logoColor=black)
![Redux Toolkit](https://img.shields.io/badge/Redux%20Toolkit-2.x-764ABC?logo=redux&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.139-009688?logo=fastapi&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-1.2-1C3C3C)
![Groq](https://img.shields.io/badge/LLM-Groq%20Llama%203.3%2070B-F55036)
![PostgreSQL](https://img.shields.io/badge/Database-PostgreSQL-4169E1?logo=postgresql&logoColor=white)
 
---
 
## Overview
 
Pharma sales reps typically log every doctor visit into a CRM by hand — a tedious, form-heavy process. **AI-CRM-HCP** flips that: the rep just *describes* the interaction in plain English in a chat panel, and an AI agent extracts the structured fields (doctor, date, topics discussed, sentiment, materials shared, follow-ups) and fills the CRM record automatically. Corrections work the same way — "actually it was Dr. John, not Dr. Smith" updates only the field that changed.
 
The core design constraint the whole app is built around: **the Interaction Details form is read-only.** There is no code path that lets a keystroke in the form update the CRM record — the only way data reaches the database is through a tool call decided by the LLM. That makes every field in the CRM traceable back to a specific AI decision.
 
## How it works
 
```
┌─────────────────────────┐        ┌──────────────────────────────────────────┐
│   React + Redux (UI)     │        │              FastAPI backend              │
│                          │        │                                            │
│  ┌────────────────────┐  │  POST  │  /chat  →  LangGraph agent                 │
│  │ Interaction Form    │◄─┼────────┼──  ai_node (Groq LLM, intent + extraction)│
│  │  (read-only)        │  │  JSON  │        │                                   │
│  └────────────────────┘  │        │        ▼ conditional routing by tool_name  │
│  ┌────────────────────┐  │        │  ┌────────────────────────────────────┐   │
│  │ AI Chat Panel        │─┼───────►│  │ log_interaction | edit_interaction │   │
│  │  (natural language)  │  │        │  │ search_interaction                 │   │
│  └────────────────────┘  │        │  │ summarize_interactions              │   │
│                          │        │  │ followup_recommendation             │   │
│  KPI cards · charts ◄────┼────────┼──└────────────────────────────────────┘   │
│  · recent interactions   │  GET   │        │                                   │
└─────────────────────────┘        │        ▼                                   │
                                    │   PostgreSQL (SQLAlchemy: HCP, Interaction) │
                                    └──────────────────────────────────────────┘
```
 
1. The rep types a message in the **AI Assistant** chat panel (e.g. *"Today I met Dr. Rajesh Sharma, discussed CardioX, sentiment was positive, shared brochures"*).
2. The message is sent to `POST /chat`. A **LangGraph** `StateGraph` runs an `ai_node` that prompts the **Groq-hosted Llama 3.3 70B** model to decide *which tool applies* and extract the relevant fields as structured JSON in the same pass.
3. A conditional edge routes the state to the matching tool node, which validates the data and writes to Postgres via SQLAlchemy.
4. The backend returns the updated field set; the frontend dispatches a single Redux action (`applyFormUpdate`) that is the **only** reducer allowed to change the form — so the UI update is always traceable to a tool result, never a direct keystroke.
5. The dashboard's KPI cards, recent-interactions list, and analytics charts re-read from the same store of interactions.
## Features
 
- 💬 **Conversational data entry** — describe a visit once; no manual form filling.
- ✏️ **Natural-language corrections** — re-state only what changed and the agent patches just those fields.
- 🔍 **HCP interaction history lookup** — ask the assistant what was discussed with a doctor last time.
- 🧠 **AI-generated interaction summaries** and **follow-up recommendations**.
- 📊 **Dashboard analytics** — KPI cards, product-discussion chart, sentiment breakdown, and an AI insights panel, all backed by a dedicated `/analytics/dashboard` endpoint.
- 🔒 **Enforced AI-only writes** — the form inputs are `readOnly`; the Redux store only accepts form updates that came back from a backend tool call.
## Tech stack
 
| Layer | Technology |
|---|---|
| Frontend | React 18, Redux Toolkit, React Router, Tailwind CSS v4, Chart.js / react-chartjs-2, Recharts, Axios, Vite |
| Backend | FastAPI, Pydantic, SQLAlchemy |
| AI / Agent | LangGraph (`StateGraph`), LangChain, Groq (`llama-3.3-70b-versatile`) |
| Database | PostgreSQL (via `psycopg2`) — MySQL/SQLite also work through the SQLAlchemy URL |
 
## The LangGraph agent
 
The agent is a single `StateGraph` with one LLM-driven decision node and five deterministic tool nodes:
 
```
ai_node (Groq LLM: classify intent + extract fields)
   │
   ├── log_interaction          → new HCP + Interaction rows in Postgres
   ├── edit_interaction         → patches the most recent interaction's changed fields
   ├── search_interaction       → looks up an HCP's logged interaction history
   ├── summarize_interactions   → LLM-generated summary of an HCP's history
   └── followup_recommendation  → LLM-generated next-step suggestions
```
 
| Tool | File | Purpose |
|---|---|---|
| `log_interaction` | `backend/app/tools/log_interaction.py` | Creates the HCP (if new) and saves a fresh interaction from the extracted fields. |
| `edit_interaction` | `backend/app/tools/edit_interaction.py` | Updates only the fields the rep corrected on the most recent logged interaction. |
| `search_interaction` | `backend/app/tools/search_interaction.py` | Retrieves past interactions for a named HCP. |
| `summarize_interactions` | `backend/app/tools/summarize_interactions.py` | Asks the LLM to summarize an HCP's interaction history. |
| `followup_recommendation` | `backend/app/tools/followup_recommendation.py` | Asks the LLM to suggest next steps based on an HCP's history. |
 
The routing logic lives in `backend/app/langgraph/graph.py`; the prompt that governs intent classification and field extraction lives in `backend/app/core/prompts.py`.
 
## Project structure
 
```
AI-CRM-HCP/
├── frontend/
│   └── src/
│       ├── pages/Dashboard.jsx                 # composes the whole screen
│       ├── components/
│       │   ├── forms/InteractionForm.jsx       # read-only CRM form (left panel)
│       │   ├── chat/ChatPanel.jsx               # AI chat (right panel)
│       │   ├── kpi/KPICards.jsx
│       │   ├── history/RecentInteractions.jsx
│       │   ├── analytics/                      # ProductChart, SentimentChart, AIInsights
│       │   └── layout/Header.jsx
│       ├── redux/interactionSlice.js            # applyFormUpdate is the only form-writer
│       └── services/api.js                      # axios client for /chat, /interactions, /analytics
├── backend/
│   └── app/
│       ├── main.py                               # FastAPI app, CORS, table creation
│       ├── api/router.py + api/routes/           # /hcp, /interaction, /chat, /analytics
│       ├── langgraph/
│       │   ├── graph.py                          # StateGraph + conditional routing
│       │   ├── nodes.py                          # ai_node: LLM call + field normalization
│       │   ├── state.py                          # CRMState typed dict
│       │   └── agent.py                          # run_agent() entry point
│       ├── tools/                                # the 5 tool implementations
│       ├── llm/groq_client.py                    # ChatGroq client
│       ├── core/{config.py, prompts.py}
│       ├── models/{hcp.py, interaction.py}       # SQLAlchemy models
│       ├── schemas/                              # Pydantic request/response models
│       ├── services/                             # chat, HCP, interaction services
│       └── database/                             # engine/session setup
└── docs/
    └── AGENT_DESIGN.md                           # agent design write-up
```
 
## Getting started
 
### Prerequisites
 
- Node.js 18+
- Python 3.11+
- A PostgreSQL instance (local or Docker) — SQLite/MySQL also work via SQLAlchemy
- A free [Groq API key](https://console.groq.com)
### 1. Backend
 
```bash
cd backend
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```
 
Create a `backend/.env` file:
 
```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=ai_crm_hcp
DB_USER=postgres
DB_PASSWORD=your_password
 
GROQ_API_KEY=your_groq_api_key_here
```
 
```bash
uvicorn app.main:app --reload --port 8000
```
 
The API is now live at `http://localhost:8000` (interactive docs at `/docs`). On startup, SQLAlchemy creates the `hcp` and `interaction` tables automatically if they don't exist.
 
### 2. Frontend
 
```bash
cd frontend
npm install
npm run dev
```
 
The app runs at `http://localhost:5173` and talks to the backend at `http://localhost:8000` by default (override with `VITE_API_BASE_URL` in a `frontend/.env`).
 
### 3. Try it
 
In the chat panel:
 
> Today at 10:30 AM I met Dr. Rajesh Sharma. We discussed CardioX. The doctor showed positive interest. I shared brochures and samples.
 
The agent should call `log_interaction` and populate the form. Then:
 
> Sorry, sentiment was actually neutral.
 
The agent should call `edit_interaction` and update only the sentiment field.
 
## API reference
 
| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/chat` | Send a natural-language message; returns the AI reply and updated form fields. |
| `GET` / `POST` | `/hcp` | List / create HCPs. |
| `GET` / `POST` | `/interaction` | List / create interactions directly (non-AI path). |
| `GET` | `/analytics/dashboard` | Aggregated KPI and chart data for the dashboard. |
 
Full interactive documentation is available at `/docs` (Swagger UI) once the backend is running.
 
## Roadmap
 
- Persist chat/session context server-side so multi-turn corrections don't rely on "most recent interaction."
- Stream live tool-call activity to the chat UI as the agent works.
- Auth and multi-rep support (interactions are currently global, not scoped to a logged-in rep).
## License
 
This project was built as a technical assessment. Feel free to fork and adapt it — no license restrictions.
