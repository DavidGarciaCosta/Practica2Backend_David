from app.core.exceptions import AppError
from app.repositories.product_repository import ProductRepository
from app.schemas.product import ProductCreate, ProductUpdate


class ProductService:
    def __init__(self, products: ProductRepository):
        self.products = products

    def list_products(self, filters: dict):
        return self.products.list(filters)

    def create_product(self, data: ProductCreate):
        payload = data.model_dump()
        payload["categoria"] = payload.get("categoria") or "General"
        return self.products.create(payload)

    def update_product(self, product_id: int, data: ProductUpdate):
        product = self.products.get(product_id)
        if not product:
            raise AppError("Producto no encontrado", 404)

        payload = data.model_dump(exclude_unset=True)
        if payload.get("categoria") == "":
            payload.pop("categoria")
        return self.products.update(product, payload)

    def delete_product(self, product_id: int) -> None:
        product = self.products.get(product_id)
        if not product:
            raise AppError("Producto no encontrado", 404)
        self.products.delete(product)
