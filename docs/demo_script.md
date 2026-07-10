# 🎥 AI-CRM-HCP Assignment Demo Script

## Introduction (30–45 seconds)

Hello everyone,

My name is **Adarsh Bind**, and today I will be presenting my AI-First CRM for Healthcare Professionals (HCP) Assignment.

This project demonstrates how an AI assistant powered by **LangGraph**, **Groq LLM**, **FastAPI**, **React**, and **PostgreSQL** can automate CRM interaction logging for pharmaceutical sales representatives.

Instead of manually filling CRM forms, the user simply describes the meeting in natural language, and the AI extracts all relevant information, stores it in the database, and automatically updates the CRM form.

---

# 1. Project Overview (1 minute)

The application consists of two main sections.

### Left Side – Interaction Details

This section displays all structured CRM information.

The form is read-only because users never enter data manually.

It is automatically updated by the AI after processing the conversation.

The fields include:

- Doctor Name
- Meeting Type
- Meeting Date
- Meeting Time
- Topics Discussed
- Materials Shared
- Sentiment
- Summary
- Follow-up Recommendation

---

### Right Side – AI Assistant

The AI Assistant allows users to describe meetings naturally.

The assistant understands natural language, identifies the user's intent, selects the appropriate LangGraph tool, and updates the CRM automatically.

The chat also displays AI responses after each operation.

---

# 2. Technology Stack (1 minute)

Frontend

- React
- Redux Toolkit
- CSS

Backend

- FastAPI
- SQLAlchemy
- PostgreSQL

Artificial Intelligence

- LangGraph
- Groq API
- Gemma2-9B-IT

Database

- PostgreSQL

---

# 3. LangGraph Workflow (1 minute)

The workflow of the application is:

User enters a natural language interaction.

↓

The message is sent to the FastAPI backend.

↓

LangGraph receives the request.

↓

The AI node extracts structured information.

↓

The appropriate tool is selected automatically.

↓

The selected tool performs the required database operation.

↓

The updated CRM data is returned to the frontend.

↓

Redux updates the Interaction Details form automatically.

---

# 4. Demonstration of LangGraph Tools

---

## Tool 1 – Log Interaction

I'll first demonstrate logging a new interaction.

Example:

Today at 10:30 AM I met Dr. Rajesh Sharma in person.

We discussed CardioX for hypertension management.

The doctor showed positive interest.

I shared brochures and a clinical study.

We agreed to meet again next month.

The AI automatically extracts:

- Doctor Name
- Meeting Date
- Meeting Time
- Meeting Type
- Topics
- Materials Shared
- Sentiment
- Summary
- Follow-up

It then stores the interaction in PostgreSQL and updates the Interaction Details panel.

---

## Tool 2 – Edit Interaction

Next, I will modify an existing interaction.

Example:

Change today's meeting sentiment to Neutral.

The AI identifies the interaction, updates only the requested field, and leaves the remaining data unchanged.

---

## Tool 3 – Search Interaction

Now I will search previous interactions.

Example:

Find my latest meeting with Dr. Rajesh Sharma.

The AI retrieves the latest interaction from PostgreSQL and displays:

- Meeting Date
- Meeting Type
- Topics
- Summary
- Materials Shared
- Sentiment
- Follow-up

It also updates the Interaction Details panel with the retrieved information.

---

## Tool 4 – Summarize Interactions

Now I will ask the AI to summarize all previous meetings.

Example:

Summarize all meetings with Dr. Rajesh Sharma.

The AI reads all stored interactions from the database and generates a concise overall summary.

---

## Tool 5 – Follow-up Recommendation

Finally, I will ask the AI for recommendations.

Example:

What should I discuss during my next visit with Dr. Rajesh Sharma?

The AI analyses previous meetings and generates practical follow-up recommendations for the next visit.

---

# 5. Backend Code Walkthrough (2 minutes)

Now I'll briefly explain the backend structure.

The backend contains:

api/

Contains FastAPI routes.

services/

Handles communication between the API and LangGraph.

langgraph/

Contains:

- Graph
- Nodes
- Agent
- State

tools/

Contains all five LangGraph tools:

- log_interaction
- edit_interaction
- search_interaction
- summarize_interactions
- followup_recommendation

models/

Contains SQLAlchemy database models.

schemas/

Contains Pydantic schemas.

database/

Handles PostgreSQL connection.

---

# 6. Frontend Code Walkthrough (2 minutes)

The frontend is built using React and Redux.

Main folders include:

components/

Contains:

- ChatPanel
- InteractionForm
- KPI Cards
- Analytics
- History

redux/

Stores application state.

services/

Contains API calls.

pages/

Contains the Dashboard page.

When the backend returns updated CRM data, Redux automatically updates the Interaction Details form without manual input.

---

# 7. Database (1 minute)

This project uses PostgreSQL.

The main tables are:

HCP

Stores doctor information.

Interaction

Stores meeting details including:

- Meeting Date
- Meeting Type
- Topics
- Summary
- Sentiment
- Materials Shared
- Follow-up

Every interaction is linked to a doctor using a foreign key.

---

# 8. What I Learned (1 minute)

Through this project I learned:

- Building AI-powered applications using LangGraph.
- Using Large Language Models through Groq.
- Designing AI workflows with multiple tools.
- Integrating FastAPI with PostgreSQL.
- Managing application state using Redux.
- Creating an AI-assisted CRM system that automatically converts natural language into structured business data.

---

# 9. Conclusion (30 seconds)

This project demonstrates how AI can simplify CRM workflows by reducing manual data entry and improving productivity for pharmaceutical sales representatives.

It combines React, FastAPI, PostgreSQL, LangGraph, and Groq to create an intelligent healthcare CRM application.

Thank you for watching my demonstration.