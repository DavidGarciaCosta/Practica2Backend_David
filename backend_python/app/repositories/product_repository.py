from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Product


class ProductRepository:
    def __init__(self, db: Session):
        self.db = db

    def list(self, filters: dict) -> list[Product]:
        statement = select(Product).order_by(Product.id.desc())

        if filters.get("name"):
            statement = statement.where(Product.nombre.ilike(f"%{filters['name']}%"))
        if filters.get("category"):
            statement = statement.where(Product.categoria.ilike(f"%{filters['category']}%"))
        if filters.get("active") is not None:
            statement = statement.where(Product.activo == filters["active"])
        if filters.get("minPrice") is not None:
            statement = statement.where(Product.precio >= filters["minPrice"])
        if filters.get("maxPrice") is not None:
            statement = statement.where(Product.precio <= filters["maxPrice"])

        return list(self.db.scalars(statement).all())

    def get(self, product_id: int) -> Product | None:
        return self.db.get(Product, product_id)

    def create(self, data: dict) -> Product:
        product = Product(**data)
        self.db.add(product)
        self.db.commit()
        self.db.refresh(product)
        return product

    def update(self, product: Product, data: dict) -> Product:
        for key, value in data.items():
            setattr(product, key, value)
        self.db.commit()
        self.db.refresh(product)
        return product

    def delete(self, product: Product) -> None:
        self.db.delete(product)
        self.db.commit()
