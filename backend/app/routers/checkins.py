from fastapi import APIRouter, Depends, Query, status

from app.dependencies import get_checkin_service, get_current_user_id
from schemas.checkin import (
    CheckinCreate,
    CheckinListResponse,
    CheckinResponse,
    CheckinStats,
)
from services.checkin_service import CheckinService

router = APIRouter(prefix="/checkins", tags=["打卡记录"])


@router.get("/stats", response_model=CheckinStats, summary="打卡统计")
async def checkin_stats(
    user_id: int = Depends(get_current_user_id),
    service: CheckinService = Depends(get_checkin_service),
) -> CheckinStats:
    return await service.stats(user_id)


@router.get("", response_model=CheckinListResponse, summary="打卡历史")
async def list_checkins(
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=20, ge=1, le=50),
    user_id: int = Depends(get_current_user_id),
    service: CheckinService = Depends(get_checkin_service),
) -> CheckinListResponse:
    return await service.list(user_id, page, page_size)


@router.post(
    "",
    response_model=CheckinResponse,
    status_code=status.HTTP_201_CREATED,
    summary="每日打卡",
)
async def create_checkin(
    payload: CheckinCreate,
    user_id: int = Depends(get_current_user_id),
    service: CheckinService = Depends(get_checkin_service),
) -> CheckinResponse:
    return await service.create(user_id, payload)


@router.delete(
    "/{checkin_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="删除打卡记录",
)
async def delete_checkin(
    checkin_id: int,
    user_id: int = Depends(get_current_user_id),
    service: CheckinService = Depends(get_checkin_service),
) -> None:
    await service.delete(user_id, checkin_id)
