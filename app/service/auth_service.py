from sqlalchemy.orm import Session

from app.models.user_model import User
from app.schemas.auth_schema import RegisterRequest
from app.utils.security import hash_password


def register_user(user: RegisterRequest, db: Session):
    existing_user = db.query(User).filter(User.email == user.email).first()

    if existing_user:
        raise ValueError("Email already registered")

    role_str = user.role.value if hasattr(user.role, "value") else str(user.role)

    new_user = User(
        name=user.name,
        email=user.email,
        password_hash=hash_password(user.password),
        role=role_str,
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user

from app.utils.security import verify_password


def authenticate_user(email: str, password: str, db: Session):
    user = db.query(User).filter(User.email == email).first()

    if not user:
        return None

    if not verify_password(password, user.password_hash):
        return None

    return user