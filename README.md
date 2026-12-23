# TaskBoard — Mini Jira Clone (MVP)

A lightweight, Jira-inspired project management application for small teams. Create
projects, organize work on a Kanban board with drag-and-drop, assign tasks,
collaborate through comments, and track everything with an activity log.

Built with **FastAPI + PostgreSQL** (backend) and **React + TypeScript + Tailwind**
(frontend), following clean architecture (repository + service layers).

**New to Python or FastAPI?** Open `backend/BACKEND_GUIDE.html` in your browser.

---

## Features

- **Authentication** — register, login, logout, JWT-protected APIs. The first
  registered user becomes an **Admin**; everyone else is a **Member**.
- **Projects** — full CRUD with search and pagination (admin-managed).
- **Kanban board** — Todo / In Progress / Done columns with **drag-and-drop**
  (React DnD). A board with the three default columns is auto-created per project.
- **Tasks** — title, description, priority, due date, assignee, status. Create,
  edit, delete, assign, change status, and move between columns.
- **Comments** — add / edit / delete comments on tasks.
- **Activity log** — every important action is recorded ("Raju moved task to Done").
- **Roles** — Admins manage projects and all tasks; members create tasks, edit
  tasks they created or are assigned, and comment.

---

## Tech Stack

| Layer    | Technologies |
|----------|--------------|
| Backend  | Python 3.12, FastAPI, SQLAlchemy 2.0, Alembic, Pydantic v2, PostgreSQL, JWT (python-jose), bcrypt |
| Frontend | React 18, TypeScript, Vite, React Router, Axios, TanStack React Query, React DnD, Tailwind CSS |
| DevOps   | Docker, Docker Compose |

---

## Project Structure

```
task-board/
├── backend/
│   ├── app/
│   │   ├── api/            # routes + dependencies (auth, projects, tasks, board, comments, users)
│   │   ├── core/           # config, security (JWT/bcrypt), exceptions
│   │   ├── database/       # SQLAlchemy base, session
│   │   ├── middleware/     # CORS setup
│   │   ├── models/         # ORM models
│   │   ├── repositories/   # data-access layer (Repository pattern)
│   │   ├── schemas/        # Pydantic schemas
│   │   ├── services/       # business logic (Service layer)
│   │   ├── utils/          # pagination helper
│   │   └── main.py         # FastAPI app
│   ├── alembic/            # database migrations
│   ├── scripts/seed.py     # optional demo data
│   ├── tests/              # pytest suite
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   ├── src/
│   │   ├── components/      # UI + Kanban (Column, TaskCard), modals, toasts
│   │   ├── contexts/        # AuthContext
│   │   ├── hooks/           # React Query hooks
│   │   ├── layouts/         # MainLayout
│   │   ├── pages/           # Login, Register, Projects, Board, Activity, NotFound
│   │   ├── routes/          # router + protected routes
│   │   ├── services/        # axios client + API endpoints
│   │   └── types/           # shared TypeScript types
│   ├── package.json
│   └── Dockerfile
└── docker-compose.yml
```

---

## Quick Start with Docker (recommended)

Requires Docker + Docker Compose.

```bash
docker compose up --build
```

Then open:

- **Frontend:** http://localhost:3000
- **API docs (Swagger):** http://localhost:8000/docs

The backend container waits for the database, runs Alembic migrations
automatically, and then serves the API.

> The first account you register becomes the Admin.

---

## Local Development

### Prerequisites

- Python 3.12+
- Node.js 20+
- PostgreSQL 14+ running locally

### 1. Database

Create the database (credentials match `backend/.env`):

```sql
CREATE DATABASE task_board;
-- user: postgres / password: techexactly  (adjust in backend/.env if different)
```

### 2. Backend

```bash
cd backend
python -m venv .venv
# Windows: .venv\Scripts\activate    |    macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt

# apply migrations
alembic upgrade head

# (optional) load demo data
python -m scripts.seed

# (optional) create a super admin (defaults: admin@pms.com / admin123)
python -m scripts.seed_superadmin

# run the API
uvicorn app.main:app --reload
```

API runs at http://localhost:8000 — docs at http://localhost:8000/docs.

### 3. Frontend

```bash
cd frontend
npm install
npm run dev
```

App runs at http://localhost:5173 (the dev `.env` points to `http://localhost:8000/api`).

---

## Environment Variables

### `backend/.env`

| Variable | Description | Default |
|----------|-------------|---------|
| `DB_HOST` / `DB_PORT` | PostgreSQL host / port | `127.0.0.1` / `5432` |
| `DB_DATABASE` | Database name | `task_board` |
| `DB_USERNAME` / `DB_PASSWORD` | DB credentials | `postgres` / `techexactly` |
| `SECRET_KEY` | JWT signing key (**change in production**) | — |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Token lifetime | `1440` |
| `BACKEND_CORS_ORIGINS` | Comma-separated allowed origins | localhost dev URLs |

### `frontend/.env`

| Variable | Description | Default |
|----------|-------------|---------|
| `VITE_API_URL` | Base URL of the backend API | `http://localhost:8000/api` |

---

## API Overview

All endpoints are prefixed with `/api`. Protected routes require
`Authorization: Bearer <token>`.

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST   | `/auth/register` | Register (first user → admin) |
| POST   | `/auth/login` | Login, returns JWT |
| GET    | `/auth/me` | Current user |
| POST   | `/auth/logout` | Logout (client discards token) |
| GET    | `/users` | List users (for assignment) |
| GET/POST | `/projects` | List / create projects |
| GET/PUT/DELETE | `/projects/{id}` | Get / update / delete a project |
| GET    | `/projects/{id}/board` | Kanban board with columns + tasks |
| GET    | `/projects/{id}/activities` | Project activity log |
| GET/POST | `/tasks` | List (filterable) / create tasks |
| GET/PUT/DELETE | `/tasks/{id}` | Get / update / delete a task |
| PUT    | `/tasks/{id}/status` | Change task status |
| PUT    | `/board/task/move` | Move a task between columns |
| GET/POST | `/tasks/{id}/comments` | List / add comments |
| PUT/DELETE | `/comments/{id}` | Edit / delete a comment |

Full interactive documentation is available at `/docs` (Swagger) and `/redoc`.

---

## Roles & Permissions

Three roles, highest to lowest: **Super Admin → Admin → Member**.

| Role | Capabilities |
|------|--------------|
| **Super Admin** | Everything an Admin can do **plus** user management — promote/demote any user via the **Users** page (`/users`) or `PUT /api/users/{id}/role`. |
| **Admin** | Create/update/delete projects, manage all tasks, edit/delete any comment. |
| **Member** | View projects, create tasks, edit tasks they created or are assigned, manage their own comments. |

The **first** registered user automatically becomes an **Admin**; everyone else is a **Member**.

### Creating a Super Admin

There are three ways:

1. **Email bootstrap** — set `SUPER_ADMIN_EMAIL` in `backend/.env` (default `admin@pms.com`).
   Whoever registers with that email is granted Super Admin automatically.
2. **Seeder** — creates the account directly (idempotent; promotes the user if it
   already exists):
   ```bash
   cd backend
   python -m scripts.seed_superadmin
   # or override: python -m scripts.seed_superadmin <email> <password> "<name>"
   ```
   Defaults: `admin@pms.com` / `admin123` (configurable via `SUPER_ADMIN_EMAIL`,
   `SUPER_ADMIN_PASSWORD`, `SUPER_ADMIN_NAME`).
3. **Promote an existing user** by email:
   ```bash
   python -m scripts.promote someone@example.com super_admin
   ```

With Docker, set `SEED_SUPER_ADMIN: "true"` (already enabled in `docker-compose.yml`)
to run the seeder automatically on startup. Guardrails: a Super Admin cannot change
their own role, and the **last** Super Admin cannot be demoted.

> ⚠️ Change the default seeded password (`admin123`) after first login.

## Testing

```bash
cd backend
pytest
```

The suite uses an in-memory SQLite database and covers authentication, role
enforcement, project/task lifecycle, comments, and activity logging.

---

## Notes & Design Decisions

- **Clean architecture:** routes → services (business logic) → repositories
  (data access) → models. Pydantic schemas validate all I/O.
- **Roles:** the first registered user is promoted to Admin automatically so the
  app is usable out of the box; subsequent users are Members.
- **Board ↔ status:** the three default columns map directly to the `todo`,
  `in_progress`, and `done` task statuses, so moving a card updates its status.
- **Stateless auth:** JWTs are stateless; logout is handled client-side by
  discarding the token.
