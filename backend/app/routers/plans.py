from fastapi import APIRouter, Depends, Query, status

from app.dependencies import get_current_user_id, get_plan_service
from schemas.plan import (
    WorkoutPlanCreate,
    WorkoutPlanListResponse,
    WorkoutPlanResponse,
    WorkoutPlanUpdate,
)
from services.plan_service import PlanService

router = APIRouter(prefix="/plans", tags=["训练计划"])


@router.get("", response_model=WorkoutPlanListResponse, summary="训练计划列表")
async def list_plans(
    goal: str | None = Query(default=None, max_length=32),
    plan_status: str | None = Query(default=None, alias="status", max_length=16),
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=12, ge=1, le=50),
    user_id: int = Depends(get_current_user_id),
    service: PlanService = Depends(get_plan_service),
) -> WorkoutPlanListResponse:
    return await service.list(user_id, goal, plan_status, page, page_size)


@router.post(
    "",
    response_model=WorkoutPlanResponse,
    status_code=status.HTTP_201_CREATED,
    summary="创建训练计划",
)
async def create_plan(
    payload: WorkoutPlanCreate,
    user_id: int = Depends(get_current_user_id),
    service: PlanService = Depends(get_plan_service),
) -> WorkoutPlanResponse:
    return await service.create(user_id, payload)


@router.get("/{plan_id}", response_model=WorkoutPlanResponse, summary="训练计划详情")
async def get_plan(
    plan_id: int,
    user_id: int = Depends(get_current_user_id),
    service: PlanService = Depends(get_plan_service),
) -> WorkoutPlanResponse:
    return await service.get(user_id, plan_id)


@router.patch("/{plan_id}", response_model=WorkoutPlanResponse, summary="更新训练计划")
async def update_plan(
    plan_id: int,
    payload: WorkoutPlanUpdate,
    user_id: int = Depends(get_current_user_id),
    service: PlanService = Depends(get_plan_service),
) -> WorkoutPlanResponse:
    return await service.update(user_id, plan_id, payload)


@router.delete("/{plan_id}", status_code=status.HTTP_204_NO_CONTENT, summary="删除训练计划")
async def delete_plan(
    plan_id: int,
    user_id: int = Depends(get_current_user_id),
    service: PlanService = Depends(get_plan_service),
) -> None:
    await service.delete(user_id, plan_id)
