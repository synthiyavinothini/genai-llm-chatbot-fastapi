
from fastapi import FastAPI
from app.api.routes.health import health_router
from app.core.config import settings

app = FastAPI(
    title=settings.APP_NAME,
    description=settings.description,
    version=settings.APP_VERSION,
)

app.include_router(health_router)