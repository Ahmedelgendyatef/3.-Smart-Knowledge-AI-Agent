
from fastapi import FastAPI

from app.core.config import settings
from app.api.documents import router as documents_router
from app.api.chat import router as chat_router


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="An AI Agent that answers questions using uploaded documents."
)


app.include_router(documents_router)
app.include_router(chat_router)


@app.get("/")
async def root():

    return {
        "message": "Smart Knowledge AI Agent is running!",
        "status": "active"
    }


@app.get("/health")
async def health_check():

    return {
        "status": "healthy"
    }
