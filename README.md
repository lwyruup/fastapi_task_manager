# FastAPI Task Manager

Task Manager is a learning Kanban-style application for managing projects, boards, columns, and tasks.  
Stack: FastAPI, SQLAlchemy, Alembic, PostgreSQL, Docker.

## Technologies
- Python 3.11
- FastAPI
- SQLAlchemy (async) + Alembic
- PostgreSQL
- JWT (python-jose)
- Docker & docker-compose
- Pytest


## Local launch
```bash
git clone https://github.com/lwyruup/fastapi_task_manager.git
cd fastapi_task_manager

python -m venv venv
source venv/bin/activate

pip install -r requirements.txt

alembic upgrade head

uvicorn app.main:app --reload

```
## Docker launch
```bash
docker compose up --build
```
