# taskflow-api

A RESTful API for managing projects and tasks with user authentication and due date tracking.

**Stack:** fastapi, sqlalchemy, psycopg2-binary, python-jose, passlib
**Features:** jwt_auth, cors

## Entities
- **User**: id, email, password_hash, created_at
- **Project**: id, name, description, user_id, created_at
- **Task**: id, title, description, status, due_date, project_id, user_id, created_at

## Endpoints
- `POST /auth/register` — Register a new user account
- `POST /auth/login` — Authenticate user and return JWT access token
- `GET /auth/me` 🔒 — Get the currently authenticated user's profile
- `GET /projects` 🔒 — List all projects belonging to the authenticated user
- `POST /projects` 🔒 — Create a new project for the authenticated user
- `GET /projects/{id}` 🔒 — Get a single project by ID
- `PUT /projects/{id}` 🔒 — Update a project by ID
- `DELETE /projects/{id}` 🔒 — Delete a project and its associated tasks by ID
- `GET /tasks` 🔒 — List all tasks for the authenticated user, optionally filtered by project_id or status
- `POST /tasks` 🔒 — Create a new task under a project
- `GET /tasks/{id}` 🔒 — Get a single task by ID
- `PUT /tasks/{id}` 🔒 — Update a task's title, description, status, or due date
- `DELETE /tasks/{id}` 🔒 — Delete a task by ID
