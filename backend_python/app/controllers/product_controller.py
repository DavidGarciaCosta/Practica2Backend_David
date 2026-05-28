import shutil
import time
from pathlib import Path

from fastapi import UploadFile

from app.controllers.serializers import serialize_product
from app.core.config import UPLOAD_DIR
from app.schemas.product import ProductCreate, ProductUpdate
from app.services.product_service import ProductService


class ProductController:
    def __init__(self, service: ProductService):
        self.service = service

    def list_products(self, filters: dict) -> list[dict]:
        return [serialize_product(product) for product in self.service.list_products(filters)]

    def create_product(
        self,
        nombre: str,
        categoria: str,
        precio: float,
        activo: str,
        imagen: UploadFile | None,
    ) -> dict:
        product = self.service.create_product(
            ProductCreate(
                nombre=nombre,
                categoria=categoria or "General",
                precio=precio,
                activo=self._parse_bool(activo),
                imagen=self._save_upload(imagen),
            )
        )
        return serialize_product(product)

    def update_product(self, product_id: int, data: ProductUpdate) -> dict:
        return serialize_product(self.service.update_product(product_id, data))

    def delete_product(self, product_id: int) -> dict:
        self.service.delete_product(product_id)
        return {"message": "Producto eliminado"}

    @staticmethod
    def _parse_bool(value) -> bool:
        return value is True or str(value).lower() == "true"

    @staticmethod
    def _save_upload(file: UploadFile | None) -> str | None:
        if file is None or not file.filename:
            return None

        UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
        suffix = Path(file.filename).suffix
        filename = f"{int(time.time() * 1000)}{suffix}"
        destination = UPLOAD_DIR / filename

        with destination.open("wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        return filename
