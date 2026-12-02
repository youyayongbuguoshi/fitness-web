from datetime import date
from types import SimpleNamespace
from unittest.mock import AsyncMock

import pytest

from models.checkin import Checkin
from models.user import User
from models.workout_plan import WorkoutPlan


@pytest.fixture
def sample_user() -> User:
    return User(
        id=1,
        email="athlete@example.com",
        username="athlete",
        password_hash="hashed",
        nickname="训练玩家",
        fitness_goal="增肌",
        experience_level="beginner",
    )


@pytest.fixture
def fake_user_repository(sample_user: User) -> SimpleNamespace:
    return SimpleNamespace(
        get_by_id=AsyncMock(return_value=sample_user),
        get_by_email=AsyncMock(return_value=None),
        get_by_username=AsyncMock(return_value=None),
        create=AsyncMock(return_value=sample_user),
    )


@pytest.fixture
def sample_plan() -> WorkoutPlan:
    return WorkoutPlan(
        id=1,
        user_id=1,
        title="力量进阶计划",
        goal="增肌",
        level="beginner",
        days_per_week=3,
        duration_weeks=4,
        exercises=[{"day": 1, "name": "深蹲", "sets": 3, "reps": "12", "rest_seconds": 60}],
        notes="保持动作标准",
        status="active",
    )


@pytest.fixture
def sample_checkin() -> Checkin:
    return Checkin(
        id=1,
        user_id=1,
        plan_id=1,
        checkin_date=date.today(),
        duration_minutes=45,
        intensity="medium",
        note="状态不错",
    )
