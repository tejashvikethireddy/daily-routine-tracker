from fastapi import FastAPI

from app.database import Base, engine, get_db
from app.routers import routines, users


Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Daily Routine Tracker",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
)
app.include_router(users.router)
app.include_router(routines.router)


@app.get("/")
def root() -> dict[str, str]:
    return {"message": "Daily Routine Tracker API is running"}


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
