
from fastapi import FastAPI
from app.api.routes.health import health_router
from app.api.routes.chat import chat_router
from app.core.config import settings
from app.core.groq_client import create_groq_client
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    #Application startup
    app.state.groq_client = create_groq_client()
    
    try:
        yield
    finally:
        #Application Shutdown
        if app.state.groq_client is not None:
            await app.state.groq_client.close()
            



    

app = FastAPI(
    title=settings.APP_NAME,
    description=settings.APP_DESCRIPTION,
    version=settings.APP_VERSION,
    lifespan=lifespan
)

app.include_router(health_router)
app.include_router(chat_router)


