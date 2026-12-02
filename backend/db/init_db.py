import asyncio

from db.base import Base
from db.session import engine
from models import import_all_models


async def create_all() -> None:
    import_all_models()
    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)


if __name__ == "__main__":
    asyncio.run(create_all())
    print("development tables created")
