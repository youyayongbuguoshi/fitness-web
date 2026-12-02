from fastapi import APIRouter, Depends, Query

from app.dependencies import get_ai_service, get_current_user_id
from schemas.ai import (
    AIChatResponse,
    AIHistoryResponse,
    ChatRequest,
    RecommendRequest,
)
from services.ai_service import AIService

router = APIRouter(prefix="/ai", tags=["AI 健身助手"])


@router.post("/chat", response_model=AIChatResponse, summary="健身问答")
async def chat(
    payload: ChatRequest,
    user_id: int = Depends(get_current_user_id),
    service: AIService = Depends(get_ai_service),
) -> AIChatResponse:
    return await service.chat(user_id, payload)


@router.post("/recommend", response_model=AIChatResponse, summary="训练计划推荐")
async def recommend(
    payload: RecommendRequest,
    user_id: int = Depends(get_current_user_id),
    service: AIService = Depends(get_ai_service),
) -> AIChatResponse:
    return await service.recommend(user_id, payload)


@router.get("/history", response_model=AIHistoryResponse, summary="会话历史")
async def history(
    session_id: str = Query(default="default", max_length=64),
    user_id: int = Depends(get_current_user_id),
    service: AIService = Depends(get_ai_service),
) -> AIHistoryResponse:
    return await service.history(user_id, session_id)
