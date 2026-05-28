from app.core.exceptions import AppError
from app.core.security import create_access_token, hash_password, verify_password
from app.repositories.user_repository import UserRepository
from app.schemas.auth import RegisterRequest


class AuthService:
    def __init__(self, users: UserRepository):
        self.users = users

    def register(self, data: RegisterRequest):
        username = data.username.strip()
        password = data.password.strip()

        if self.users.username_exists(username):
            raise AppError("Ya existe un usuario con ese nombre.", 400)

        return self.users.create(username, hash_password(password), "user")

    def login(self, username: str, password: str) -> str:
        normalized_username = str(username or "").strip()
        normalized_password = str(password or "").strip()
        user = self.users.get_by_username(normalized_username)

        if not user or not verify_password(normalized_password, user.password):
            raise AppError("Credenciales invalidas", 401)

        return create_access_token(
            {"id": str(user.id), "sub": user.username, "username": user.username, "role": user.role}
        )
