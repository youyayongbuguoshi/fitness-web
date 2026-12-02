from types import SimpleNamespace
from unittest.mock import AsyncMock

import pytest

from schemas.ai import ChatRequest, RecommendRequest
from services.ai_service import AIService


def make_service() -> AIService:
    message_repository = SimpleNamespace(
        list_by_session=AsyncMock(return_value=[]),
        create_many=AsyncMock(),
    )
    user_repository = SimpleNamespace(get_by_id=AsyncMock(return_value=None))
    return AIService(message_repository, user_repository)


@pytest.mark.asyncio
async def test_chat_uses_rule_based_fallback() -> None:
    service = make_service()
    result = await service.chat(1, ChatRequest(message="如何安排增肌训练？"))
    assert result.degraded is True
    assert "增肌训练" in result.reply
    assert result.session_id == "default"
    service.message_repository.create_many.assert_awaited_once()


@pytest.mark.asyncio
async def test_recommend_returns_structured_plan() -> None:
    service = make_service()
    result = await service.recommend(
        1,
        RecommendRequest(goal="减脂", level="beginner", days_per_week=4),
    )
    assert result.degraded is True
    assert result.recommendation is not None
    assert result.recommendation["goal"] == "减脂"
    assert len(result.recommendation["weekly_schedule"]) == 4
