from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials
from sqlalchemy.ext.asyncio import AsyncSession

from core.security import bearer_scheme, decode_access_token, get_bearer_token
from db.session import get_db_session
from repositories.ai_message_repository import AIMessageRepository
from repositories.checkin_repository import CheckinRepository
from repositories.plan_repository import PlanRepository
from repositories.user_repository import UserRepository
from services.ai_service import AIService
from services.auth_service import AuthService
from services.checkin_service import CheckinService
from services.plan_service import PlanService


def get_user_repository(session: AsyncSession = Depends(get_db_session)) -> UserRepository:
    return UserRepository(session)


def get_plan_repository(session: AsyncSession = Depends(get_db_session)) -> PlanRepository:
    return PlanRepository(session)


def get_checkin_repository(session: AsyncSession = Depends(get_db_session)) -> CheckinRepository:
    return CheckinRepository(session)


def get_ai_message_repository(session: AsyncSession = Depends(get_db_session)) -> AIMessageRepository:
    return AIMessageRepository(session)


def get_auth_service(repository: UserRepository = Depends(get_user_repository)) -> AuthService:
    return AuthService(repository)


def get_plan_service(repository: PlanRepository = Depends(get_plan_repository)) -> PlanService:
    return PlanService(repository)


def get_checkin_service(
    repository: CheckinRepository = Depends(get_checkin_repository),
) -> CheckinService:
    return CheckinService(repository)


def get_ai_service(
    message_repository: AIMessageRepository = Depends(get_ai_message_repository),
    user_repository: UserRepository = Depends(get_user_repository),
) -> AIService:
    return AIService(message_repository, user_repository)


async def get_current_user_id(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme),
) -> int:
    return decode_access_token(get_bearer_token(credentials))
