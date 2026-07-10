from app.database.session import SessionLocal
from app.models.hcp import HCP
from app.models.interaction import Interaction
from app.langgraph.state import CRMState
from app.llm.groq_client import llm


def followup_recommendation_tool(state: CRMState):
    db = SessionLocal()

    try:
        data = state["extracted_data"]
        doctor_name = data.get("doctor_name")

        if not doctor_name:
            state["success"] = False
            state["error"] = "Doctor name not found."
            return state

        hcp = (
            db.query(HCP)
            .filter(HCP.doctor_name == doctor_name)
            .first()
        )

        if hcp is None:
            state["success"] = False
            state["error"] = f"{doctor_name} not found."
            return state

        interactions = (
            db.query(Interaction)
            .filter(Interaction.hcp_id == hcp.id)
            .all()
        )

        history = ""

        for interaction in interactions:
            history += f"""
Date: {interaction.meeting_date}
Meeting Type: {interaction.meeting_type}
Topics: {interaction.topics}
Summary: {interaction.summary}
Sentiment: {interaction.sentiment}
Materials Shared: {interaction.materials_shared}
Follow Up: {interaction.follow_up}

"""

        prompt = f"""
You are a pharmaceutical CRM assistant.

Below is the interaction history with the doctor.

{history}

Suggest:

1. What should be discussed in the next meeting?
2. Which product should receive more attention?
3. What follow-up action should the sales representative perform?

Return a professional recommendation.
"""

        response = llm.invoke(prompt)

        state["success"] = True
        state["response"] = response.content
        state["extracted_data"]["recommendation"] = response.content

    except Exception as e:

        state["success"] = False
        state["error"] = str(e)

    finally:
        db.close()

    return state