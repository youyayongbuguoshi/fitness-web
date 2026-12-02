from datetime import date, timedelta
from types import SimpleNamespace
from unittest.mock import AsyncMock

import pytest

from core.errors import AppError
from schemas.checkin import CheckinCreate
from services.checkin_service import CheckinService


def make_repository(sample_checkin) -> SimpleNamespace:
    return SimpleNamespace(
        get_by_date=AsyncMock(return_value=None),
        get_by_id=AsyncMock(return_value=sample_checkin),
        create=AsyncMock(return_value=sample_checkin),
        delete=AsyncMock(),
        list=AsyncMock(return_value=([sample_checkin], 1)),
        stats=AsyncMock(
            return_value={
                "total_checkins": 3,
                "total_minutes": 120,
                "average_minutes": 40.0,
            }
        ),
        list_dates=AsyncMock(
            return_value=[
                date.today() - timedelta(days=2),
                date.today() - timedelta(days=1),
                date.today(),
            ]
        ),
    )


@pytest.mark.asyncio
async def test_create_checkin(sample_checkin) -> None:
    service = CheckinService(make_repository(sample_checkin))
    payload = CheckinCreate(
        plan_id=1,
        checkin_date=date.today(),
        duration_minutes=45,
        intensity="medium",
        note="状态不错",
    )
    result = await service.create(1, payload)
    assert result.duration_minutes == 45
    assert result.intensity == "medium"


@pytest.mark.asyncio
async def test_create_checkin_rejects_future_date(sample_checkin) -> None:
    service = CheckinService(make_repository(sample_checkin))
    payload = CheckinCreate(
        checkin_date=date.today() + timedelta(days=1),
        duration_minutes=45,
    )
    with pytest.raises(AppError) as exc:
        await service.create(1, payload)
    assert exc.value.code == "future_date"


@pytest.mark.asyncio
async def test_create_checkin_rejects_duplicate(sample_checkin) -> None:
    repository = make_repository(sample_checkin)
    repository.get_by_date.return_value = sample_checkin
    service = CheckinService(repository)
    payload = CheckinCreate(checkin_date=date.today(), duration_minutes=45)
    with pytest.raises(AppError) as exc:
        await service.create(1, payload)
    assert exc.value.code == "duplicate_checkin"


@pytest.mark.asyncio
async def test_stats_calculates_streak(sample_checkin) -> None:
    service = CheckinService(make_repository(sample_checkin))
    result = await service.stats(1)
    assert result.current_streak == 3
    assert result.longest_streak == 3
    assert result.weekly_count == 3
    assert result.total_minutes == 120
