from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class ExerciseItem(BaseModel):
    day: int = Field(ge=1, le=7)
    name: str = Field(min_length=1, max_length=80)
    sets: int = Field(default=3, ge=1, le=12)
    reps: str = Field(default="12", max_length=32)
    rest_seconds: int = Field(default=60, ge=0, le=600)
    notes: str = Field(default="", max_length=200)


class WorkoutPlanCreate(BaseModel):
    title: str = Field(min_length=2, max_length=120)
    goal: str = Field(default="增肌", max_length=32)
    level: str = Field(default="beginner", max_length=32)
    days_per_week: int = Field(default=3, ge=1, le=7)
    duration_weeks: int = Field(default=4, ge=1, le=52)
    exercises: list[ExerciseItem] = Field(default_factory=list, max_length=80)
    notes: str = Field(default="", max_length=1000)
    status: str = Field(default="active", max_length=16)


class WorkoutPlanUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=2, max_length=120)
    goal: str | None = Field(default=None, max_length=32)
    level: str | None = Field(default=None, max_length=32)
    days_per_week: int | None = Field(default=None, ge=1, le=7)
    duration_weeks: int | None = Field(default=None, ge=1, le=52)
    exercises: list[ExerciseItem] | None = Field(default=None, max_length=80)
    notes: str | None = Field(default=None, max_length=1000)
    status: str | None = Field(default=None, max_length=16)


class WorkoutPlanResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    title: str
    goal: str
    level: str
    days_per_week: int
    duration_weeks: int
    exercises: list[dict]
    notes: str
    status: str
    created_at: datetime | None = None
    updated_at: datetime | None = None


class WorkoutPlanListResponse(BaseModel):
    items: list[WorkoutPlanResponse]
    total: int
    page: int
    page_size: int
