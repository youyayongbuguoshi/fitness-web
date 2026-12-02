from __future__ import annotations

from fastapi import status

from core.errors import AppError
from models.workout_plan import WorkoutPlan
from repositories.plan_repository import PlanRepository
from schemas.plan import (
    WorkoutPlanCreate,
    WorkoutPlanListResponse,
    WorkoutPlanResponse,
    WorkoutPlanUpdate,
)

ALLOWED_GOALS = {"增肌", "减脂", "塑形", "提升耐力", "保持健康"}
ALLOWED_LEVELS = {"beginner", "intermediate", "advanced"}
ALLOWED_STATUS = {"active", "completed", "archived"}


class PlanService:
    def __init__(self, repository: PlanRepository) -> None:
        self.repository = repository

    async def create(self, user_id: int, payload: WorkoutPlanCreate) -> WorkoutPlanResponse:
        self._validate(payload.goal, payload.level, payload.status, payload.exercises)
        plan = WorkoutPlan(
            user_id=user_id,
            title=payload.title.strip(),
            goal=payload.goal,
            level=payload.level,
            days_per_week=payload.days_per_week,
            duration_weeks=payload.duration_weeks,
            exercises=[item.model_dump() for item in payload.exercises],
            notes=payload.notes,
            status=payload.status,
        )
        return WorkoutPlanResponse.model_validate(await self.repository.create(plan))

    async def update(
        self, user_id: int, plan_id: int, payload: WorkoutPlanUpdate
    ) -> WorkoutPlanResponse:
        plan = await self._owned_plan(user_id, plan_id)
        values = payload.model_dump(exclude_unset=True)
        if "exercises" in values and values["exercises"] is not None:
            values["exercises"] = [item.model_dump() for item in values["exercises"]]
        goal = values.get("goal", plan.goal)
        level = values.get("level", plan.level)
        status_value = values.get("status", plan.status)
        exercises = values.get("exercises", plan.exercises or [])
        self._validate(goal, level, status_value, exercises)
        updated = await self.repository.update(plan, values)
        return WorkoutPlanResponse.model_validate(updated)

    async def delete(self, user_id: int, plan_id: int) -> None:
        plan = await self._owned_plan(user_id, plan_id)
        await self.repository.delete(plan)

    async def get(self, user_id: int, plan_id: int) -> WorkoutPlanResponse:
        return WorkoutPlanResponse.model_validate(await self._owned_plan(user_id, plan_id))

    async def list(
        self,
        user_id: int,
        goal: str | None,
        status: str | None,
        page: int,
        page_size: int,
    ) -> WorkoutPlanListResponse:
        safe_page = max(1, min(page, 10_000))
        safe_size = max(1, min(page_size, 50))
        plans, total = await self.repository.list(
            user_id, goal, status, safe_page, safe_size
        )
        return WorkoutPlanListResponse(
            items=[WorkoutPlanResponse.model_validate(plan) for plan in plans],
            total=total,
            page=safe_page,
            page_size=safe_size,
        )

    async def _owned_plan(self, user_id: int, plan_id: int) -> WorkoutPlan:
        plan = await self.repository.get_by_id(plan_id, user_id)
        if plan is None:
            raise AppError("训练计划不存在", status.HTTP_404_NOT_FOUND, "plan_not_found")
        return plan

    @staticmethod
    def _validate(goal: str, level: str, plan_status: str, exercises: list) -> None:
        if goal not in ALLOWED_GOALS:
            raise AppError("不支持的训练目标", status.HTTP_422_UNPROCESSABLE_CONTENT, "invalid_goal")
        if level not in ALLOWED_LEVELS:
            raise AppError("不支持的训练难度", status.HTTP_422_UNPROCESSABLE_CONTENT, "invalid_level")
        if plan_status not in ALLOWED_STATUS:
            raise AppError("不支持的计划状态", status.HTTP_422_UNPROCESSABLE_CONTENT, "invalid_status")
        if not exercises:
            raise AppError("请至少添加一个训练动作", status.HTTP_422_UNPROCESSABLE_CONTENT, "empty_exercises")
