from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, Field


class CheckinCreate(BaseModel):
    plan_id: int | None = None
    checkin_date: date
    duration_minutes: int = Field(ge=1, le=1440)
    intensity: str = Field(default="medium", max_length=16)
    note: str = Field(default="", max_length=500)


class CheckinResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    plan_id: int | None
    checkin_date: date
    duration_minutes: int
    intensity: str
    note: str
    created_at: datetime | None = None


class CheckinStats(BaseModel):
    total_checkins: int
    total_minutes: int
    average_minutes: float
    weekly_count: int
    current_streak: int
    longest_streak: int
    completion_rate: int


class CheckinListResponse(BaseModel):
    items: list[CheckinResponse]
    total: int
    page: int
    page_size: int
