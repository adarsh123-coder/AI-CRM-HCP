from app.database.session import SessionLocal
from app.models.hcp import HCP
from app.models.interaction import Interaction
from app.langgraph.state import CRMState


def search_interaction_tool(state: CRMState):
    db = SessionLocal()

    try:

        data = state["extracted_data"]

        doctor_name = data.get("doctor_name")

        if not doctor_name:
            state["success"] = False
            state["error"] = "Doctor name not found."
            state["response"] = "Please specify the doctor's name."
            return state

        hcp = (
            db.query(HCP)
            .filter(HCP.doctor_name == doctor_name)
            .first()
        )

        if hcp is None:
            state["success"] = False
            state["error"] = f"{doctor_name} not found."
            state["response"] = f"No records found for {doctor_name}."
            return state

        interactions = (
            db.query(Interaction)
            .filter(Interaction.hcp_id == hcp.id)
            .order_by(Interaction.meeting_date.desc())
            .all()
        )

        if not interactions:
            state["success"] = False
            state["response"] = "No interactions found."
            return state

        latest = interactions[0]

        # -------------------------------------------------
        # IMPORTANT
        # Update extracted_data so frontend fills the form
        # -------------------------------------------------

        state["extracted_data"].update({

            "doctor_name": doctor_name,

            "meeting_date": str(latest.meeting_date),

            "meeting_time": (
                str(latest.meeting_time)
                if hasattr(latest, "meeting_time")
                and latest.meeting_time
                else ""
            ),

            "meeting_type": latest.meeting_type or "",

            "topics": latest.topics or "",

            "summary": latest.summary or "",

            "sentiment": latest.sentiment or "",

            "materials_shared": latest.materials_shared or "",

            "follow_up": latest.follow_up or "",

        })

        response = f"""
Latest Interaction Found

👨‍⚕️ Doctor: {doctor_name}

📅 Meeting Date:
{latest.meeting_date}

📍 Meeting Type:
{latest.meeting_type}

💬 Topics Discussed:
{latest.topics or "N/A"}

📦 Materials Shared:
{latest.materials_shared or "N/A"}

😊 Sentiment:
{latest.sentiment or "N/A"}

📝 Summary:
{latest.summary or "N/A"}

➡ Follow Up:
{latest.follow_up or "N/A"}

Total Previous Interactions:
{len(interactions)}
"""

        state["response"] = response.strip()

        state["success"] = True

        state["extracted_data"]["results"] = [

            {

                "meeting_date": str(i.meeting_date),

                "meeting_time": (
                    str(i.meeting_time)
                    if hasattr(i, "meeting_time")
                    and i.meeting_time
                    else ""
                ),

                "meeting_type": i.meeting_type,

                "topics": i.topics,

                "summary": i.summary,

                "sentiment": i.sentiment,

                "materials_shared": i.materials_shared,

                "follow_up": i.follow_up,

            }

            for i in interactions

        ]

    except Exception as e:

        db.rollback()

        state["success"] = False

        state["error"] = str(e)

        state["response"] = "Error while searching interactions."

    finally:

        db.close()

    return state