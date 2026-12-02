from __future__ import annotations

from datetime import date, timedelta

from fastapi import status

from core.errors import AppError
from models.checkin import Checkin
from repositories.checkin_repository import CheckinRepository
from schemas.checkin import (
    CheckinCreate,
    CheckinListResponse,
    CheckinResponse,
    CheckinStats,
)

ALLOWED_INTENSITY = {"low", "medium", "high"}


class CheckinService:
    def __init__(self, repository: CheckinRepository) -> None:
        self.repository = repository

    async def create(self, user_id: int, payload: CheckinCreate) -> CheckinResponse:
        if payload.checkin_date > date.today():
            raise AppError("不能提前打卡未来日期", status.HTTP_422_UNPROCESSABLE_CONTENT, "future_date")
        if payload.intensity not in ALLOWED_INTENSITY:
            raise AppError("训练强度无效", status.HTTP_422_UNPROCESSABLE_CONTENT, "invalid_intensity")
        if await self.repository.get_by_date(user_id, payload.checkin_date):
            raise AppError("该日期已经打卡", status.HTTP_409_CONFLICT, "duplicate_checkin")

        checkin = Checkin(
            user_id=user_id,
            plan_id=payload.plan_id,
            checkin_date=payload.checkin_date,
            duration_minutes=payload.duration_minutes,
            intensity=payload.intensity,
            note=payload.note,
        )
        return CheckinResponse.model_validate(await self.repository.create(checkin))

    async def delete(self, user_id: int, checkin_id: int) -> None:
        checkin = await self.repository.get_by_id(checkin_id, user_id)
        if checkin is None:
            raise AppError("打卡记录不存在", status.HTTP_404_NOT_FOUND, "checkin_not_found")
        await self.repository.delete(checkin)

    async def list(
        self, user_id: int, page: int, page_size: int
    ) -> CheckinListResponse:
        safe_page = max(1, min(page, 10_000))
        safe_size = max(1, min(page_size, 50))
        checkins, total = await self.repository.list(user_id, safe_page, safe_size)
        return CheckinListResponse(
            items=[CheckinResponse.model_validate(item) for item in checkins],
            total=total,
            page=safe_page,
            page_size=safe_size,
        )

    async def stats(self, user_id: int) -> CheckinStats:
        base = await self.repository.stats(user_id)
        dates = await self.repository.list_dates(user_id)
        date_set = set(dates)
        today = date.today()
        week_start = today - timedelta(days=6)

        return CheckinStats(
            total_checkins=base["total_checkins"],
            total_minutes=base["total_minutes"],
            average_minutes=base["average_minutes"],
            weekly_count=sum(1 for item in dates if week_start <= item <= today),
            current_streak=self._current_streak(date_set, today),
            longest_streak=self._longest_streak(dates),
            completion_rate=self._completion_rate(base["total_checkins"], dates),
        )

    @staticmethod
    def _current_streak(dates: set[date], today: date) -> int:
        cursor = today if today in dates else today - timedelta(days=1)
        streak = 0
        while cursor in dates:
            streak += 1
            cursor -= timedelta(days=1)
        return streak

    @staticmethod
    def _longest_streak(dates: list[date]) -> int:
        longest = 0
        current = 0
        previous: date | None = None
        for item in dates:
            current = current + 1 if previous and item - previous == timedelta(days=1) else 1
            longest = max(longest, current)
            previous = item
        return longest

    @staticmethod
    def _completion_rate(total: int, dates: list[date]) -> int:
        if not dates:
            return 0
        span = (max(dates) - min(dates)).days + 1
        return min(100, round(total / max(span, 1) * 100))
