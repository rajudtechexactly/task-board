"""CORS: which websites are allowed to call our API.

A middleware is code that runs around EVERY request, before and after the
route. Browsers block a website from reading answers from another address
unless that address allows it. Our React app (localhost:5173) and this API
(localhost:8000) are different addresses, so we must allow it here.
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings


def add_cors(app: FastAPI) -> None:
    # "http://a.com, http://b.com" -> ["http://a.com", "http://b.com"]
    allowed_origins = []
    for origin in settings.BACKEND_CORS_ORIGINS.split(","):
        if origin.strip():
            allowed_origins.append(origin.strip())

    app.add_middleware(
        CORSMiddleware,
        allow_origins=allowed_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
