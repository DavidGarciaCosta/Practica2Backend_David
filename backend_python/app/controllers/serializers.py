from app.models import Product, User


def serialize_user(user: User) -> dict:
    return {"_id": str(user.id), "username": user.username, "role": user.role}


def serialize_product(product: Product) -> dict:
    return {
        "_id": str(product.id),
        "nombre": product.nombre,
        "categoria": product.categoria,
        "precio": product.precio,
        "imagen": product.imagen,
        "activo": product.activo,
    }
