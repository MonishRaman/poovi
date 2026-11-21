from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.security.rate_limiter import RateLimitMiddleware
from app.api.database import router as database_router
from app.api.auth import router as auth_router
from app.api.users import router as users_router
from app.api.memory import router as memory_router
from app.chat.router import router as chat_router
from app.api.goals import router as goals_router
from app.api.brain import router as brain_router
from app.api.planner import router as planner_router
from app.api.knowledge import router as knowledge_router
from app.api.conversations import router as conversations_router


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
)

# Security Middleware: Rate Limiting
app.add_middleware(
    RateLimitMiddleware,
    enabled=settings.RATE_LIMIT_ENABLED,
)

# Enable CORS for frontend applications
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS if settings.CORS_ORIGINS else ["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(database_router)
app.include_router(auth_router)
app.include_router(users_router)
app.include_router(memory_router)
app.include_router(chat_router)
app.include_router(conversations_router)
app.include_router(
    goals_router,
    prefix="/api/v1",
)
app.include_router(
    brain_router,
    prefix="/api/v1",
)
app.include_router(
    planner_router,
    prefix="/api/v1",
)
app.include_router(
    knowledge_router,
    prefix="/api/v1",
)


@app.get("/")
def root():
    return {
        "message": "Welcome to Poovi API",
        "version": settings.APP_VERSION,
    }


@app.get("/health")
@app.get("/api/v1/health")
def health():
    return {
        "status": "healthy",
        "service": settings.APP_NAME,
        "version": settings.APP_VERSION,
    }