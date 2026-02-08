# EOEX-SOSX

Mobile-first SPA scaffold with MVC-style backend architecture, PostgreSQL, and Docker.

## Quick start (local)

1) Create venv and install backend deps

2) Run database, backend, and frontend using Docker

3) Run tests and security checks

4) Run schema deploy + seed

See scripts for automation.

## Key scripts

- `scripts/db_deploy.sh` -> migrations + seed
- `scripts/run_tests.sh` -> unit + security checks
- `scripts/watch_tests.sh` -> watch mode
- `scripts/git_commit_push.sh` -> stage/commit/push

## URLs

- Frontend: http://localhost:5173
- Backend API: http://localhost:8000/api/v1
- Postgres (host): localhost:5433

## Default admin

- Email: `admin@eoex.local`
- Password: `ChangeMe123!`

## Seeded test users

- Board: `board@eoex.local` / `BoardPass123!`
- Community: `community@eoex.local` / `Community123!`

## Architecture

- **Model**: SQLAlchemy models, Alembic migrations, seeding, metadata deploy
- **Controller**: FastAPI routers and services
- **View**: Static SPA (HTML/CSS/JS) with dynamic themes
