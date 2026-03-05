from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.config import get_settings
from app.database import connect_db, close_db
from app.routers import sessions, mentees, buddies, admin


@asynccontextmanager
async def lifespan(app: FastAPI):
    # DB connection is done on first request (avoids startup failure if Atlas SSL fails on this machine)
    yield
    close_db()


app = FastAPI(
    title="BuddyMatch API",
    description="Match new upcoming students(Mentees) with higher semester buddies(Buddies)",
)

settings = get_settings()
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(sessions.router)
app.include_router(mentees.router)
app.include_router(buddies.router)
app.include_router(admin.router)


@app.exception_handler(Exception)
async def catch_all(_request: Request, exc: Exception):
    """Return the real error so the frontend can show it instead of 'Internal Server Error'."""
    detail = getattr(exc, "detail", str(exc))
    if isinstance(detail, list):
        detail = detail[0] if detail else str(exc)
    elif not isinstance(detail, str):
        detail = str(exc)
    return JSONResponse(
        status_code=getattr(exc, "status_code", 500),
        content={"detail": detail},
    )


#Minimal health check
@app.get("/health")
def health():
    return {"status": "ok"}
