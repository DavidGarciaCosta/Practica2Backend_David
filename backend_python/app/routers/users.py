from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.controllers.user_controller import UserController
from app.core.database import get_db
from app.repositories.user_repository import UserRepository
from app.routers.dependencies import require_admin
from app.schemas.user import UserCreate, UserUpdate
from app.services.user_service import UserService


router = APIRouter(prefix="/api/users", tags=["users"])


def get_user_controller(db: Session = Depends(get_db)) -> UserController:
    service = UserService(UserRepository(db))
    return UserController(service)


@router.get("")
def get_users(_admin=Depends(require_admin), controller: UserController = Depends(get_user_controller)):
    return controller.list_users()


@router.post("", status_code=201)
def create_user(
    data: UserCreate,
    _admin=Depends(require_admin),
    controller: UserController = Depends(get_user_controller),
):
    return controller.create_user(data)


@router.put("/{user_id}")
def update_user(
    user_id: int,
    data: UserUpdate,
    _admin=Depends(require_admin),
    controller: UserController = Depends(get_user_controller),
):
    return controller.update_user(user_id, data)


@router.delete("/{user_id}")
def delete_user(
    user_id: int,
    _admin=Depends(require_admin),
    controller: UserController = Depends(get_user_controller),
):
    return controller.delete_user(user_id)
