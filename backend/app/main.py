"""The starting point of the backend.

`uvicorn app.main:app` means: open app/main.py and run the object named `app`.
"""
import logging

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.api.router import api_router
from app.core.config import settings
from app.middleware.cors import add_cors

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("taskboard")

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description="TaskBoard — a lightweight Jira-inspired project management API.",
    openapi_url=f"{settings.API_V1_PREFIX}/openapi.json",
)

add_cors(app)


@app.exception_handler(Exception)
def handle_unexpected_error(request: Request, error: Exception):
    """If our code crashes: log the details, but show the user a safe message."""
    logger.error(
        "Error on %s %s", request.method, request.url.path, exc_info=error
    )
    return JSONResponse(
        status_code=500, content={"detail": "An unexpected error occurred"}
    )


@app.get("/", tags=["Health"])
def root():
    return {"message": f"Welcome to {settings.PROJECT_NAME} API", "docs": "/docs"}


@app.get("/health", tags=["Health"])
def health():
    return {"status": "ok", "service": settings.PROJECT_NAME}


# Connect all the routes. The prefix is added in front of every URL,
# so "/projects" becomes "/api/projects".
app.include_router(api_router, prefix=settings.API_V1_PREFIX)
