import pytest

from core.errors import AppError
from core.security import hash_password, verify_password
from schemas.auth import LoginRequest, RegisterRequest
from services.auth_service import AuthService


def test_password_hash_and_verify() -> None:
    password_hash = hash_password("strong-password")
    assert password_hash != "strong-password"
    assert verify_password("strong-password", password_hash)
    assert not verify_password("wrong-password", password_hash)


@pytest.mark.asyncio
async def test_register_creates_token(fake_user_repository) -> None:
    service = AuthService(fake_user_repository)
    payload = RegisterRequest(
        email="athlete@example.com",
        username="athlete",
        password="strong-password",
    )
    result = await service.register(payload)
    assert result.token_type == "bearer"
    assert result.access_token
    fake_user_repository.create.assert_awaited_once()


@pytest.mark.asyncio
async def test_register_rejects_duplicate_email(fake_user_repository) -> None:
    fake_user_repository.get_by_email.return_value = object()
    service = AuthService(fake_user_repository)
    payload = RegisterRequest(
        email="athlete@example.com",
        username="athlete",
        password="strong-password",
    )
    with pytest.raises(AppError) as exc:
        await service.register(payload)
    assert exc.value.code == "email_exists"


@pytest.mark.asyncio
async def test_login_rejects_wrong_password(fake_user_repository, sample_user) -> None:
    sample_user.password_hash = hash_password("right-password")
    fake_user_repository.get_by_email.return_value = sample_user
    service = AuthService(fake_user_repository)
    with pytest.raises(AppError) as exc:
        await service.login(
            LoginRequest(email="athlete@example.com", password="wrong-password")
        )
    assert exc.value.code == "invalid_credentials"
