from datetime import date

from app.database.session import SessionLocal
from app.models.hcp import HCP
from app.models.interaction import Interaction
from app.langgraph.state import CRMState


def log_interaction_tool(state: CRMState):
    """
    Save a new HCP interaction to the database.

    Expected extracted_data:
    {
        doctor_name,
        hospital,
        specialization,
        meeting_date,
        meeting_time,
        meeting_type,
        topics,
        summary,
        sentiment,
        materials_shared,
        follow_up
    }
    """

    db = SessionLocal()

    try:
        data = state["extracted_data"]

        doctor_name = data.get("doctor_name", "").strip()

        if not doctor_name:
            raise ValueError("Doctor name is required.")

        # ----------------------------------------------------
        # Find Existing HCP
        # ----------------------------------------------------
        hcp = (
            db.query(HCP)
            .filter(HCP.doctor_name == doctor_name)
            .first()
        )

        # ----------------------------------------------------
        # Create HCP if not found
        # ----------------------------------------------------
        if hcp is None:
            hcp = HCP(
                doctor_name=doctor_name,
                hospital=data.get("hospital", ""),
                specialization=data.get("specialization", ""),
            )

            db.add(hcp)
            db.commit()
            db.refresh(hcp)

        # ----------------------------------------------------
        # Parse Meeting Date
        # ----------------------------------------------------
        meeting_date = date.today()

        if data.get("meeting_date"):
            try:
                meeting_date = date.fromisoformat(
                    data["meeting_date"]
                )
            except Exception:
                meeting_date = date.today()

        # ----------------------------------------------------
        # Meeting Time
        # ----------------------------------------------------
        meeting_time = data.get("meeting_time", "").strip()

        # ----------------------------------------------------
        # Create Interaction
        # ----------------------------------------------------
        interaction = Interaction(
            hcp_id=hcp.id,

            meeting_date=meeting_date,

            meeting_time=meeting_time,

            meeting_type=data.get(
                "meeting_type",
                "In Person",
            ),

            topics=data.get("topics", ""),

            summary=data.get("summary", ""),

            sentiment=data.get("sentiment", ""),

            materials_shared=data.get(
                "materials_shared",
                "",
            ),

            follow_up=data.get(
                "follow_up",
                "",
            ),
        )

        db.add(interaction)
        db.commit()
        db.refresh(interaction)

        state["success"] = True

        state["response"] = (
            f"Interaction saved successfully for "
            f"{doctor_name}."
        )

    except Exception as e:

        db.rollback()

        state["success"] = False

        state["error"] = str(e)

        state["response"] = (
            "Failed to save interaction."
        )

    finally:
        db.close()

    return state