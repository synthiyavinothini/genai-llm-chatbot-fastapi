
from fastapi import FastAPI, APIRouter
from app.api.routes.health import health_router

app = FastAPI(
    title="Conversational Chat Assistant",
    description="A conversational AI chat assistant",
    version="1.0.0"
)

app.include_router(health_router)