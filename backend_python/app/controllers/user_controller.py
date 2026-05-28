from app.controllers.serializers import serialize_user
from app.schemas.user import UserCreate, UserUpdate
from app.services.user_service import UserService


class UserController:
    def __init__(self, service: UserService):
        self.service = service

    def list_users(self) -> list[dict]:
        return [serialize_user(user) for user in self.service.list_users()]

    def create_user(self, data: UserCreate) -> dict:
        user = self.service.create_user(data)
        return {"message": "Usuario creado con exito", "user": serialize_user(user)}

    def update_user(self, user_id: int, data: UserUpdate) -> dict:
        return serialize_user(self.service.update_user(user_id, data))

    def delete_user(self, user_id: int) -> dict:
        self.service.delete_user(user_id)
        return {"message": "Usuario eliminado"}
