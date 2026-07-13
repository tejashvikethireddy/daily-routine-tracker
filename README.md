# Daily Routine Tracker

A small FastAPI + SQLite project for multiple users to register, log in, and track their daily routines.

## Features

- User registration and JWT login
- Per-user daily routine entries
- CRUD endpoints for routine items
- SQLite persistence

## Quick Start

1. Create and activate a virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the app:

```bash
uvicorn app.main:app --reload
```

4. Open the docs:

```text
http://127.0.0.1:8000/docs
```

## Environment Variables

- `SECRET_KEY`: JWT signing key. Defaults to a development-only value.
- `ACCESS_TOKEN_EXPIRE_MINUTES`: Token lifetime in minutes. Defaults to `60`.

## Main Endpoints

- `POST /auth/register`
- `POST /auth/login`
- `GET /users/me`
- `POST /routines`
- `GET /routines`
- `GET /routines/{routine_id}`
- `PUT /routines/{routine_id}`
- `PATCH /routines/{routine_id}/complete`
- `DELETE /routines/{routine_id}`

