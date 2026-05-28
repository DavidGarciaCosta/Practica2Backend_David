from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jwt import ExpiredSignatureError, InvalidTokenError
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.exceptions import AppError
from app.core.security import decode_access_token
from app.models import User
from app.repositories.user_repository import UserRepository


bearer = HTTPBearer(auto_error=False)


def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer),
    db: Session = Depends(get_db),
) -> User:
    if credentials is None:
        raise AppError("No autorizado", 401)

    try:
        payload = decode_access_token(credentials.credentials)
    except ExpiredSignatureError:
        raise AppError("Token expirado", 401)
    except InvalidTokenError:
        raise AppError("Token invalido", 401)

    user_id = payload.get("id")
    if user_id is None:
        raise AppError("Token invalido", 401)

    try:
        user = UserRepository(db).get(int(user_id))
    except (TypeError, ValueError):
        raise AppError("Token invalido", 401)

    if not user:
        raise AppError("Usuario no encontrado", 401)
    return user


def require_admin(current_user: User = Depends(get_current_user)) -> User:
    if current_user.role != "admin":
        raise AppError("Solo admin", 403)
    return current_user
