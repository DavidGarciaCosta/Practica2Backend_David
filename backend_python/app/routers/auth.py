from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.controllers.auth_controller import AuthController
from app.core.database import get_db
from app.repositories.user_repository import UserRepository
from app.schemas.auth import LoginRequest, RegisterRequest
from app.services.auth_service import AuthService


router = APIRouter(prefix="/api", tags=["auth"])


def get_auth_controller(db: Session = Depends(get_db)) -> AuthController:
    service = AuthService(UserRepository(db))
    return AuthController(service)


@router.post("/login")
def login(data: LoginRequest, controller: AuthController = Depends(get_auth_controller)):
    return controller.login(data)


@router.post("/register", status_code=201)
def register(data: RegisterRequest, controller: AuthController = Depends(get_auth_controller)):
    return controller.register(data)
