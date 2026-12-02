from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field, StringConstraints
from typing_extensions import Annotated

Username = Annotated[str, StringConstraints(min_length=2, max_length=64)]


class RegisterRequest(BaseModel):
    email: EmailStr
    username: Username
    password: Annotated[str, StringConstraints(min_length=8, max_length=128)]
    nickname: str = Field(default="", max_length=64)
    fitness_goal: str = Field(default="保持健康", max_length=32)
    experience_level: str = Field(default="beginner", max_length=32)


class LoginRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=1, max_length=128)


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    email: str
    username: str
    nickname: str
    fitness_goal: str
    experience_level: str
    created_at: datetime | None = None
