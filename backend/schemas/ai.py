from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=1000)
    session_id: str = Field(default="default", max_length=64)


class RecommendRequest(BaseModel):
    session_id: str = Field(default="default", max_length=64)
    goal: str = Field(default="增肌", max_length=32)
    level: str = Field(default="beginner", max_length=32)
    days_per_week: int = Field(default=3, ge=1, le=7)
    limitations: str = Field(default="", max_length=300)
    notes: str = Field(default="", max_length=300)


class AIMessageResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    role: str
    message_type: str
    content: str
    created_at: datetime | None = None


class AIChatResponse(BaseModel):
    reply: str
    recommendation: dict | None = None
    session_id: str
    degraded: bool = False


class AIHistoryResponse(BaseModel):
    items: list[AIMessageResponse]
    session_id: str
