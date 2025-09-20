from fastapi import FastAPI
from app.auth.routes import router as auth_router
from app.projects.routes import router as projects_router
from app.tasks.routes import router as tasks_router
from app.core.logging import setup_logging, RequestLoggingMiddleware

setup_logging()
app = FastAPI(title="Task Manager API", version="0.1.0")
app.add_middleware(RequestLoggingMiddleware)

@app.get("/healthz")
async def healthz():
    return {"status": "ok"}


app.include_router(auth_router, prefix="/auth", tags=["auth"])
app.include_router(projects_router, prefix="/projects", tags=["projects"])
app.include_router(tasks_router, prefix="/tm", tags=["task-manager"])
