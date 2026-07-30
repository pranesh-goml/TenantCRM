from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user_model import User
from app.repositories.user_repository import UserRepository
from app.schemas.auth_schema import RegisterRequest
from app.utils.security import hash_password, verify_password


async def register_user(user: RegisterRequest, db: AsyncSession):
    existing_user = await UserRepository.get_by_email(db, user.email)

    if existing_user:
        raise ValueError("Email already registered")

    role_str = user.role.value if hasattr(user.role, "value") else str(user.role)
    hashed_pwd = await hash_password(user.password)

    new_user = User(
        name=user.name,
        email=user.email,
        password_hash=hashed_pwd,
        role=role_str,
    )

    return await UserRepository.create(db, new_user)


async def authenticate_user(email: str, password: str, db: AsyncSession):
    user = await UserRepository.get_by_email(db, email)

    if not user:
        return None

    if not await verify_password(password, user.password_hash):
        return None

    return user