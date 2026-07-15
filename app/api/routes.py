from fastapi import APIRouter

from app.config.settings import settings
from app.schemas.query import QueryRequest, QueryResponse
from app.services.adk_runner import run

router = APIRouter()


@router.get("/health")
def health():
    return {"status": "healthy"}


@router.get("/version")
def version():
    return {
        "project": settings.PROJECT_NAME,
        "version": settings.VERSION,
        "model": settings.VERTEX_MODEL,
    }


@router.post("/query", response_model=QueryResponse)
def query(request: QueryRequest):
    response = run(request.query)

    return QueryResponse(
        response=response
    )