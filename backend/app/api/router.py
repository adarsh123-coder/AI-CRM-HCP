from fastapi import APIRouter

# Import API Routes
from app.api.routes.chat import router as chat_router
from app.api.routes.hcp import router as hcp_router
from app.api.routes.interaction import router as interaction_router
from app.api.routes.analytics import router as analytics_router

# Main API Router
api_router = APIRouter()

# Register Routes
api_router.include_router(hcp_router)
api_router.include_router(interaction_router)
api_router.include_router(chat_router)
api_router.include_router(analytics_router)