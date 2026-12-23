from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, get_db
from app.models.user import User
from app.schemas.activity_log import ActivityLogPage
from app.schemas.board import BoardOut
from app.schemas.common import Message
from app.schemas.project import ProjectCreate, ProjectOut, ProjectPage, ProjectUpdate
from app.services.activity_log import ActivityLogService
from app.services.board import BoardService
from app.services.project import ProjectService

router = APIRouter(prefix="/projects", tags=["Projects"])


@router.get("", response_model=ProjectPage)
def list_projects(
    page: int = Query(1, ge=1),  # default 1, must be 1 or more
    size: int = Query(20, ge=1, le=100),  # default 20, from 1 to 100
    search: str | None = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return ProjectService(db).list(page, size, search)


@router.post("", response_model=ProjectOut, status_code=201)
def create_project(
    data: ProjectCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return ProjectService(db).create(data, current_user)


@router.get("/{project_id}", response_model=ProjectOut)
def get_project(
    project_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return ProjectService(db).get(project_id)


@router.put("/{project_id}", response_model=ProjectOut)
def update_project(
    project_id: int,
    data: ProjectUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return ProjectService(db).update(project_id, data, current_user)


@router.delete("/{project_id}", response_model=Message)
def delete_project(
    project_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    ProjectService(db).delete(project_id, current_user)
    return {"detail": "Project deleted successfully"}


@router.get("/{project_id}/board", response_model=BoardOut)
def get_board(
    project_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return BoardService(db).get_board(project_id)


@router.get("/{project_id}/activities", response_model=ActivityLogPage)
def list_activities(
    project_id: int,
    page: int = Query(1, ge=1),
    size: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return ActivityLogService(db).list_by_project(project_id, page, size)
