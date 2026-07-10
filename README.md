# AI-First CRM — HCP Module: Log Interaction Screen

An AI-first "Log HCP Interaction" screen for pharma sales reps. The screen is a
split layout:

- **Left — Interaction Details panel**: a structured form (HCP name, date,
  time, attendees, topics, materials/samples, sentiment, outcomes, follow-ups).
  **This form is read-only** — it is never typed into directly.
- **Right — AI Assistant chat panel**: the rep describes the visit/call in
  plain English (or corrects it), and a **LangGraph agent** running on a
  **Groq LLM** (`gemma2-9b-it`, with `llama-3.3-70b-versatile` as fallback)
  decides which **tool** to call to update the left panel.

## Why it works this way (design rationale)

The task requires the AI to *drive* the UI, not just chat next to it. So the
frontend never writes to Redux state for the form directly from user input —
the **only** reducer that changes the form (`applyFormUpdate`) is called with
the JSON that comes back from the backend's `/api/chat` endpoint, after the
LangGraph agent has run its tools. This is what proves, in the demo video,
that "the AI is filling the form."

## The 5 LangGraph tools

| # | Tool | Purpose |
|---|------|---------|
| 1 | `log_interaction` *(mandatory)* | Parses a fresh natural-language description ("Met Dr. Smith, discussed Product X, positive sentiment") and extracts structured fields (name, date, time, sentiment, topics, outcomes...) into the empty form. |
| 2 | `edit_interaction` *(mandatory)* | Updates only the specific fields the rep corrects afterward ("actually it was Dr. John, sentiment negative"), leaving everything else untouched. |
| 3 | `suggest_followups` | Generates 2–4 AI-suggested next steps (e.g. "Schedule follow-up in 2 weeks") once enough context exists. |
| 4 | `search_hcp_history` | Looks up the rep's past logged interactions with a named HCP from the database, so the assistant can give context. |
| 5 | `add_material_sample` | Records brochures/leave-behinds and drug samples mentioned in the chat; appends rather than overwrites. |

All 5 tools are bound to the Groq LLM via function-calling. The LLM decides
which tool(s) to call from the rep's message; a small LangGraph graph
(`agent -> tools -> agent -> ...`) executes them and merges the results into
the form state, which is returned to the frontend and applied via Redux.

## Tech stack (as required by the brief)

- Frontend: **React + Redux Toolkit**, Google **Inter** font
- Backend: **Python + FastAPI**
- AI agent: **LangGraph** + **Groq** (`gemma2-9b-it` primary, `llama-3.3-70b-versatile` fallback)
- Database: **PostgreSQL / MySQL** via SQLAlchemy (SQLite supported for zero-setup local dev — see note below)

## Project structure

```
AI-CRM-HCP/
├── frontend/         React + Redux split-screen UI
│   └── src/
│       ├── components/forms/InteractionForm.jsx   (left panel, read-only)
│       ├── components/chat/ChatPanel.jsx           (right panel, AI chat)
│       ├── redux/                                  (store + interactionSlice)
│       └── services/api.js                         (calls backend /api/chat)
├── backend/
│   └── app/
│       ├── langgraph/agent.py     the StateGraph: agent_node + tools_node
│       ├── tools/tools.py         the 5 tools
│       ├── api/routes.py          /api/chat, /api/interactions
│       ├── models/, schemas/      SQLAlchemy models + Pydantic schemas
│       └── database/db.py         SQLAlchemy engine/session
└── docs/
```

## How to run it

### 1. Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env
# edit .env: paste your GROQ_API_KEY (create one free at https://console.groq.com)
# and set DATABASE_URL to your Postgres/MySQL instance
# (a local sqlite file works out of the box for quick testing if you leave
#  DATABASE_URL as sqlite:///./ai_crm.db, but the assignment asks for
#  Postgres/MySQL for the actual submission)

uvicorn app.main:app --reload --port 8000
```

Backend runs at `http://localhost:8000`. Interactive API docs at
`http://localhost:8000/docs`.

### 2. Frontend

```bash
cd frontend
npm install
npm run dev
```

Frontend runs at `http://localhost:5173` and calls the backend at
`http://localhost:8000/api` (override with a `.env` containing
`VITE_API_BASE_URL=...` if needed).

### 3. Try it

In the chat panel, type:

> Today I met with Dr. Smith and discussed Product X efficacy. The sentiment was positive and I shared the brochures.

The AI should call `log_interaction` (and possibly `add_material_sample`) and
the left form should populate automatically. Then try:

> Sorry, the name was actually Dr. John and the sentiment was negative.

The AI should call `edit_interaction` and update only those two fields.

## What's implemented vs. what you should verify/extend before submitting

This is a complete, runnable skeleton implementing every requirement in the
brief exactly as specified. Before you submit, you should:

1. **Get your own Groq API key** and drop it into `backend/.env` — I cannot
   create one for you.
2. **Point `DATABASE_URL` at a real Postgres or MySQL instance** (local
   Docker Postgres is easiest: `docker run -e POSTGRES_PASSWORD=postgres -p 5432:5432 postgres`).
3. **Run both servers locally and actually test the chat flow** — LLM tool-calling
   behavior varies by prompt, so test with the exact example sentences above
   and tweak the system prompt in `agent.py` if the model misses a field.
4. **Record the 10–15 min walkthrough video** per the brief: show the frontend,
   demo all 5 tools working, briefly explain the code structure, and summarize
   what you understood from the task.
5. **Push to a GitHub repo** and submit via the Google Form link in the assignment.

## Notes on the tech choices

- `gemma2-9b-it` is small and fast but can be inconsistent with complex
  multi-field extraction — the fallback to `llama-3.3-70b-versatile` in
  `agent.py`'s `_get_llm()` is there for robustness; mention this trade-off
  in your video since the brief explicitly allows using the 70b model "for context."
- The form fields in the UI are intentionally `readOnly`/`disabled` — this is
  the enforcement mechanism for the brief's core rule ("you must not fill the
  form manually").
