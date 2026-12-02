from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from models.ai_message import AIMessage


class AIMessageRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def create(self, message: AIMessage) -> AIMessage:
        self.session.add(message)
        await self.session.commit()
        await self.session.refresh(message)
        return message

    async def create_many(self, messages: list[AIMessage]) -> list[AIMessage]:
        self.session.add_all(messages)
        await self.session.commit()
        for message in messages:
            await self.session.refresh(message)
        return messages

    async def list_by_session(
        self, user_id: int, session_id: str, limit: int = 50
    ) -> list[AIMessage]:
        result = await self.session.execute(
            select(AIMessage)
            .where(AIMessage.user_id == user_id, AIMessage.session_id == session_id)
            .order_by(AIMessage.created_at.asc(), AIMessage.id.asc())
            .limit(limit)
        )
        return list(result.scalars().all())
