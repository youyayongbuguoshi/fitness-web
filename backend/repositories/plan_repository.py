from __future__ import annotations

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from models.workout_plan import WorkoutPlan


class PlanRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def get_by_id(self, plan_id: int, user_id: int) -> WorkoutPlan | None:
        result = await self.session.execute(
            select(WorkoutPlan).where(WorkoutPlan.id == plan_id, WorkoutPlan.user_id == user_id)
        )
        return result.scalar_one_or_none()

    async def create(self, plan: WorkoutPlan) -> WorkoutPlan:
        self.session.add(plan)
        await self.session.commit()
        await self.session.refresh(plan)
        return plan

    async def update(self, plan: WorkoutPlan, values: dict) -> WorkoutPlan:
        for key, value in values.items():
            setattr(plan, key, value)
        await self.session.commit()
        await self.session.refresh(plan)
        return plan

    async def delete(self, plan: WorkoutPlan) -> None:
        await self.session.delete(plan)
        await self.session.commit()

    async def list(
        self,
        user_id: int,
        goal: str | None,
        status: str | None,
        page: int,
        page_size: int,
    ) -> tuple[list[WorkoutPlan], int]:
        conditions = [WorkoutPlan.user_id == user_id]
        if goal:
            conditions.append(WorkoutPlan.goal == goal)
        if status:
            conditions.append(WorkoutPlan.status == status)

        total = await self.session.scalar(
            select(func.count()).select_from(WorkoutPlan).where(*conditions)
        )
        result = await self.session.execute(
            select(WorkoutPlan)
            .where(*conditions)
            .order_by(WorkoutPlan.updated_at.desc())
            .offset((page - 1) * page_size)
            .limit(page_size)
        )
        return list(result.scalars().all()), int(total or 0)
