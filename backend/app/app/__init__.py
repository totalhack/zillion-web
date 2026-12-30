from fastapi import FastAPI

from app.core.config import settings


app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url="/openapi.json",
    docs_url=None,  # Disable Swagger docs
    redoc_url="/docs",  # Serve redocs from here instead
)
