
from fastapi import APIRouter
from app.core.config import settings
from app.schemas.common import HealthResponse

health_router = APIRouter(
        prefix="/api/v1",
        tags=["Health"],
    )

@health_router.get("/health", response_model=HealthResponse)
def health():
    return HealthResponse(
        status = "healthy",
        application = settings.APP_NAME,
        version = settings.APP_VERSION,
    )

