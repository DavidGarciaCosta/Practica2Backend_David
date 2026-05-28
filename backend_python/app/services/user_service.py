from app.core.exceptions import AppError
from app.core.security import hash_password
from app.repositories.user_repository import UserRepository
from app.schemas.user import UserCreate, UserUpdate


class UserService:
    def __init__(self, users: UserRepository):
        self.users = users

    def list_users(self):
        return self.users.list()

    def create_user(self, data: UserCreate):
        username = data.username.strip()
        password = data.password.strip()

        if self.users.username_exists(username):
            raise AppError("Ya existe un usuario con ese nombre.", 400)

        return self.users.create(username, hash_password(password), data.role)

    def update_user(self, user_id: int, data: UserUpdate):
        user = self.users.get(user_id)
        if not user:
            raise AppError("Usuario no encontrado.", 404)

        username = data.username.strip()
        if self.users.username_exists(username, exclude_id=user_id):
            raise AppError("Ya existe un usuario con ese nombre.", 400)

        update_data = {"username": username, "role": data.role}
        if data.password:
            update_data["password"] = hash_password(data.password.strip())

        return self.users.update(user, update_data)

    def delete_user(self, user_id: int) -> None:
        user = self.users.get(user_id)
        if not user:
            raise AppError("Usuario no encontrado.", 404)
        self.users.delete(user)
