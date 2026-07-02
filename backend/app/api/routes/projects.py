from math import ceil

from fastapi import APIRouter, Query, status

from app.api.deps import CurrentUser, DbSession
from app.schemas.activity_log import ActivityLogOut
from app.schemas.board import BoardOut
from app.schemas.common import Message, PaginatedResponse
from app.schemas.project import ProjectCreate, ProjectOut, ProjectUpdate
from app.services.activity_log import ActivityLogService
from app.services.board import BoardService
from app.services.project import ProjectService

router = APIRouter(prefix="/projects", tags=["Projects"])


@router.get("", response_model=PaginatedResponse[ProjectOut], summary="List projects")
def list_projects(
    db: DbSession,
    current_user: CurrentUser,
    page: int = Query(1, ge=1),
    size: int = Query(20, ge=1, le=100),
    search: str | None = Query(None),
) -> PaginatedResponse[ProjectOut]:
    items, total = ProjectService(db).list(page, size, search)
    return PaginatedResponse[ProjectOut](
        items=[ProjectOut.model_validate(p) for p in items],
        total=total,
        page=page,
        size=size,
        pages=ceil(total / size) if total else 0,
    )


@router.post(
    "",
    response_model=ProjectOut,
    status_code=status.HTTP_201_CREATED,
    summary="Create a project",
)
def create_project(
    data: ProjectCreate, db: DbSession, current_user: CurrentUser
) -> ProjectOut:
    return ProjectService(db).create(data, current_user)


@router.get("/{project_id}", response_model=ProjectOut, summary="Get a project")
def get_project(
    project_id: int, db: DbSession, current_user: CurrentUser
) -> ProjectOut:
    return ProjectService(db).get(project_id)


@router.put("/{project_id}", response_model=ProjectOut, summary="Update a project")
def update_project(
    project_id: int,
    data: ProjectUpdate,
    db: DbSession,
    current_user: CurrentUser,
) -> ProjectOut:
    return ProjectService(db).update(project_id, data, current_user)


@router.delete(
    "/{project_id}", response_model=Message, summary="Delete a project"
)
def delete_project(
    project_id: int, db: DbSession, current_user: CurrentUser
) -> Message:
    ProjectService(db).delete(project_id, current_user)
    return Message(detail="Project deleted successfully")


@router.get(
    "/{project_id}/board", response_model=BoardOut, summary="Get the kanban board"
)
def get_board(
    project_id: int, db: DbSession, current_user: CurrentUser
) -> BoardOut:
    return BoardService(db).get_board(project_id)


@router.get(
    "/{project_id}/activities",
    response_model=PaginatedResponse[ActivityLogOut],
    summary="Get project activity log",
)
def get_activities(
    project_id: int,
    db: DbSession,
    current_user: CurrentUser,
    page: int = Query(1, ge=1),
    size: int = Query(20, ge=1, le=100),
) -> PaginatedResponse[ActivityLogOut]:
    items, total = ActivityLogService(db).list_by_project(project_id, page, size)
    return PaginatedResponse[ActivityLogOut](
        items=[ActivityLogOut.model_validate(a) for a in items],
        total=total,
        page=page,
        size=size,
        pages=ceil(total / size) if total else 0,
    )
