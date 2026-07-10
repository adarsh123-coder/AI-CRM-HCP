from fastapi import APIRouter

from app.schemas.chat import ChatRequest
from app.services.chat_service import chat_response

router = APIRouter(
    prefix="/chat",
    tags=["Chat"],
)


@router.post("/")
def chat(request: ChatRequest):
    """
    AI Chat Endpoint
    """

    return chat_response(request.message)