from app.schemas.auth import LoginRequest, RegisterRequest
from app.services.auth_service import AuthService


class AuthController:
    def __init__(self, service: AuthService):
        self.service = service

    def login(self, data: LoginRequest) -> dict:
        token = self.service.login(data.username, data.password)
        return {"token": token}

    def register(self, data: RegisterRequest) -> dict:
        self.service.register(data)
        return {"message": "Usuario registrado con exito"}
