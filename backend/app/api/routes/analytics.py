from fastapi import APIRouter

from app.analytics.dashboard import get_dashboard_data

router = APIRouter(
    prefix="/analytics",
    tags=["Analytics"],
)


@router.get("/dashboard")
def dashboard():
    """
    Dashboard Analytics
    """
    return get_dashboard_data()