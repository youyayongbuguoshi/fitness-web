from fastapi import status

from core.errors import AppError
from core.security import create_access_token, hash_password, verify_password
from models.user import User
from repositories.user_repository import UserRepository
from schemas.auth import LoginRequest, RegisterRequest, TokenResponse, UserResponse


class AuthService:
    def __init__(self, user_repository: UserRepository) -> None:
        self.user_repository = user_repository

    async def register(self, payload: RegisterRequest) -> TokenResponse:
        email = payload.email.lower()
        if await self.user_repository.get_by_email(email):
            raise AppError("该邮箱已注册", status.HTTP_409_CONFLICT, "email_exists")
        if await self.user_repository.get_by_username(payload.username):
            raise AppError("该用户名已被使用", status.HTTP_409_CONFLICT, "username_exists")

        user = User(
            email=email,
            username=payload.username,
            password_hash=hash_password(payload.password),
            nickname=payload.nickname or payload.username,
            fitness_goal=payload.fitness_goal,
            experience_level=payload.experience_level,
        )
        created = await self.user_repository.create(user)
        return TokenResponse(access_token=create_access_token(created.id))

    async def login(self, payload: LoginRequest) -> TokenResponse:
        user = await self.user_repository.get_by_email(payload.email.lower())
        if user is None or not verify_password(payload.password, user.password_hash):
            raise AppError("邮箱或密码错误", status.HTTP_401_UNAUTHORIZED, "invalid_credentials")
        return TokenResponse(access_token=create_access_token(user.id))

    async def get_profile(self, user_id: int) -> UserResponse:
        user = await self.user_repository.get_by_id(user_id)
        if user is None:
            raise AppError("用户不存在", status.HTTP_404_NOT_FOUND, "user_not_found")
        return UserResponse.model_validate(user)
