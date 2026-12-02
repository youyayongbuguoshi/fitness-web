from __future__ import annotations

from datetime import date

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from models.checkin import Checkin


class CheckinRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def get_by_date(self, user_id: int, checkin_date: date) -> Checkin | None:
        result = await self.session.execute(
            select(Checkin).where(
                Checkin.user_id == user_id, Checkin.checkin_date == checkin_date
            )
        )
        return result.scalar_one_or_none()

    async def get_by_id(self, checkin_id: int, user_id: int) -> Checkin | None:
        result = await self.session.execute(
            select(Checkin).where(Checkin.id == checkin_id, Checkin.user_id == user_id)
        )
        return result.scalar_one_or_none()

    async def create(self, checkin: Checkin) -> Checkin:
        self.session.add(checkin)
        await self.session.commit()
        await self.session.refresh(checkin)
        return checkin

    async def delete(self, checkin: Checkin) -> None:
        await self.session.delete(checkin)
        await self.session.commit()

    async def list(
        self, user_id: int, page: int, page_size: int
    ) -> tuple[list[Checkin], int]:
        total = await self.session.scalar(
            select(func.count()).select_from(Checkin).where(Checkin.user_id == user_id)
        )
        result = await self.session.execute(
            select(Checkin)
            .where(Checkin.user_id == user_id)
            .order_by(Checkin.checkin_date.desc())
            .offset((page - 1) * page_size)
            .limit(page_size)
        )
        return list(result.scalars().all()), int(total or 0)

    async def stats(self, user_id: int) -> dict:
        row = (
            await self.session.execute(
                select(
                    func.count(Checkin.id),
                    func.coalesce(func.sum(Checkin.duration_minutes), 0),
                    func.coalesce(func.avg(Checkin.duration_minutes), 0),
                ).where(Checkin.user_id == user_id)
            )
        ).one()
        return {
            "total_checkins": int(row[0]),
            "total_minutes": int(row[1]),
            "average_minutes": round(float(row[2]), 1),
        }

    async def list_dates(self, user_id: int) -> list[date]:
        result = await self.session.execute(
            select(Checkin.checkin_date)
            .where(Checkin.user_id == user_id)
            .order_by(Checkin.checkin_date.asc())
        )
        return list(result.scalars().all())
