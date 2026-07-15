from fastapi import FastAPI

from app.api.routes import router
from app.config.settings import settings

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION
)

app.include_router(router)


@app.get("/")
def root():

    return {
        "application": settings.PROJECT_NAME,
        "version": settings.VERSION,
        "status": "running"
    }