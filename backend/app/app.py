from contextlib import asynccontextmanager
from collections.abc import AsyncGenerator
import logging

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.routers import ai, auth, checkins, plans
from core.config import settings
from core.errors import AppError, app_error_handler, unexpected_error_handler, validation_error_handler
from core.logging import configure_logging
from db.session import dispose_engine

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    configure_logging()
    logger.info("%s starting in %s mode", settings.app_name, settings.environment)
    yield
    await dispose_engine()
    logger.info("%s stopped", settings.app_name)


app = FastAPI(
    title=settings.app_name,
    description="PulseFit 健身管理 API：认证、训练计划、打卡与 AI 助手。",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origin_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_exception_handler(AppError, app_error_handler)
app.add_exception_handler(RequestValidationError, validation_error_handler)
app.add_exception_handler(Exception, unexpected_error_handler)

app.include_router(auth.router, prefix="/api")
app.include_router(plans.router, prefix="/api")
app.include_router(checkins.router, prefix="/api")
app.include_router(ai.router, prefix="/api")


@app.get("/api/health", tags=["系统"], summary="健康检查")
async def health() -> dict[str, str]:
    return {"status": "ok", "app": settings.app_name}


@app.get("/", include_in_schema=False)
async def root() -> JSONResponse:
    return JSONResponse({"message": "PulseFit API is running", "docs": "/docs"})
