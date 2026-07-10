from app.database.session import SessionLocal
from app.models.hcp import HCP
from app.models.interaction import Interaction
from app.langgraph.state import CRMState


def edit_interaction_tool(state: CRMState):
    db = SessionLocal()

    try:
        data = state["extracted_data"]

        doctor_name = data.get("doctor_name")
        sentiment = data.get("sentiment")

        # Get latest interaction
        interaction = (
            db.query(Interaction)
            .order_by(Interaction.id.desc())
            .first()
        )

        if interaction is None:
            state["success"] = False
            state["error"] = "No interaction found."
            return state

        # Update doctor if supplied
        if doctor_name:

            hcp = (
                db.query(HCP)
                .filter(HCP.doctor_name == doctor_name)
                .first()
            )

            if hcp is None:
                hcp = HCP(
                    doctor_name=doctor_name
                )
                db.add(hcp)
                db.commit()
                db.refresh(hcp)

            interaction.hcp_id = hcp.id

        # Update sentiment only if supplied
        if sentiment:
            interaction.sentiment = sentiment

        db.commit()

        state["success"] = True
        state["response"] = "Interaction updated successfully."

    except Exception as e:

        db.rollback()

        state["success"] = False
        state["error"] = str(e)

    finally:
        db.close()

    return state