from fastapi import APIRouter, Depends, File, Form, Query, UploadFile
from sqlalchemy.orm import Session

from app.controllers.product_controller import ProductController
from app.core.database import get_db
from app.repositories.product_repository import ProductRepository
from app.routers.dependencies import require_admin
from app.schemas.product import ProductUpdate
from app.services.product_service import ProductService


router = APIRouter(prefix="/api/productos", tags=["products"])


def get_product_controller(db: Session = Depends(get_db)) -> ProductController:
    service = ProductService(ProductRepository(db))
    return ProductController(service)


@router.get("")
def get_products(
    name: str | None = None,
    category: str | None = None,
    active: bool | None = None,
    minPrice: float | None = Query(default=None, ge=0),
    maxPrice: float | None = Query(default=None, ge=0),
    controller: ProductController = Depends(get_product_controller),
):
    filters = {
        "name": name,
        "category": category,
        "active": active,
        "minPrice": minPrice,
        "maxPrice": maxPrice,
    }
    return controller.list_products(filters)


@router.post("", status_code=201)
def create_product(
    nombre: str = Form(..., min_length=3),
    categoria: str = Form("General", min_length=2),
    precio: float = Form(..., gt=0),
    activo: str = Form("true"),
    imagen: UploadFile | None = File(default=None),
    _admin=Depends(require_admin),
    controller: ProductController = Depends(get_product_controller),
):
    return controller.create_product(nombre, categoria, precio, activo, imagen)


@router.put("/{product_id}")
def update_product(
    product_id: int,
    data: ProductUpdate,
    _admin=Depends(require_admin),
    controller: ProductController = Depends(get_product_controller),
):
    return controller.update_product(product_id, data)


@router.delete("/{product_id}")
def delete_product(
    product_id: int,
    _admin=Depends(require_admin),
    controller: ProductController = Depends(get_product_controller),
):
    return controller.delete_product(product_id)
