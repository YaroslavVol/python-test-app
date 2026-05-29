from fastapi import FastAPI

from app.api.task import router as task
from app.core.config import settings

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    debug=settings.APP_DEBUG,
    description="API для управления задачами"
)

app.include_router(task, prefix="/tasks", tags=["tasks"])

@app.get("/health")
def health_check():
    return {"status": "ok"}
