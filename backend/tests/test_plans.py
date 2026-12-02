from types import SimpleNamespace
from unittest.mock import AsyncMock

import pytest

from core.errors import AppError
from schemas.plan import ExerciseItem, WorkoutPlanCreate, WorkoutPlanUpdate
from services.plan_service import PlanService


def make_repository(sample_plan) -> SimpleNamespace:
    return SimpleNamespace(
        get_by_id=AsyncMock(return_value=sample_plan),
        create=AsyncMock(return_value=sample_plan),
        update=AsyncMock(return_value=sample_plan),
        delete=AsyncMock(),
        list=AsyncMock(return_value=([sample_plan], 1)),
    )


@pytest.mark.asyncio
async def test_create_plan(sample_plan) -> None:
    service = PlanService(make_repository(sample_plan))
    payload = WorkoutPlanCreate(
        title="力量进阶计划",
        goal="增肌",
        exercises=[ExerciseItem(day=1, name="深蹲", sets=3, reps="12", rest_seconds=60)],
    )
    result = await service.create(1, payload)
    assert result.title == sample_plan.title
    assert result.goal == "增肌"


@pytest.mark.asyncio
async def test_create_plan_rejects_empty_exercises(sample_plan) -> None:
    service = PlanService(make_repository(sample_plan))
    payload = WorkoutPlanCreate(title="空计划", goal="增肌", exercises=[])
    with pytest.raises(AppError) as exc:
        await service.create(1, payload)
    assert exc.value.code == "empty_exercises"


@pytest.mark.asyncio
async def test_update_plan_checks_ownership(sample_plan) -> None:
    repository = make_repository(sample_plan)
    repository.get_by_id.return_value = None
    service = PlanService(repository)
    with pytest.raises(AppError) as exc:
        await service.update(1, 99, WorkoutPlanUpdate(title="新计划"))
    assert exc.value.code == "plan_not_found"


@pytest.mark.asyncio
async def test_list_plan_pagination(sample_plan) -> None:
    service = PlanService(make_repository(sample_plan))
    result = await service.list(1, None, None, 1, 12)
    assert result.total == 1
    assert result.page == 1
    assert result.page_size == 12
