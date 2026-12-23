"""Collects all the route files into one router. main.py connects it to the app."""
from fastapi import APIRouter

from app.api.routes import auth, board, comments, projects, tasks, users

api_router = APIRouter()
api_router.include_router(auth.router)
api_router.include_router(users.router)
api_router.include_router(projects.router)
api_router.include_router(tasks.router)
api_router.include_router(board.router)
api_router.include_router(comments.router)
