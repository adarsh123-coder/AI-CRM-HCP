from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.db import get_db
from app.schemas.schemas import ChatRequest, ChatResponse, InteractionState
from app.langgraph.agent import run_agent
from app.services.interaction_service import save_interaction, list_interactions

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
def chat(payload: ChatRequest, db: Session = Depends(get_db)):
    """Main endpoint the right-hand AI Assistant panel calls on every message."""
    result = run_agent(
        user_message=payload.message,
        current_form=payload.current_form_state.model_dump(),
        db=db,
    )

    # persist as we go so nothing is lost if the rep navigates away
    if result["tool_calls"]:
        save_interaction(db, result["updated_form_state"])

    return ChatResponse(
        reply=result["reply"],
        updated_form_state=InteractionState(**result["updated_form_state"]),
        tool_calls=result["tool_calls"],
    )


@router.get("/interactions", response_model=list[InteractionState])
def get_interactions(db: Session = Depends(get_db)):
    rows = list_interactions(db)
    return [InteractionState.model_validate(r) for r in rows]


@router.get("/health")
def health():
    return {"status": "ok"}
