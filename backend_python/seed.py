from app.core.database import Base, SessionLocal, engine
from app.core.security import hash_password
from app.models import Product, User
from app.repositories.user_repository import UserRepository


def seed():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        users = UserRepository(db)
        if not users.get_by_username("admin"):
            users.create("admin", hash_password("admin123"), "admin")
        if not users.get_by_username("user"):
            users.create("user", hash_password("user123"), "user")

        if db.query(Product).count() == 0:
            db.add_all(
                [
                    Product(nombre="Teclado mecanico", categoria="Perifericos", precio=79.99, activo=True),
                    Product(nombre="Monitor 27 pulgadas", categoria="Pantallas", precio=219.5, activo=True),
                    Product(nombre="Raton inalambrico", categoria="Perifericos", precio=34.9, activo=False),
                ]
            )
            db.commit()

        print("Seed completado: admin/admin123 y user/user123")
    finally:
        db.close()


if __name__ == "__main__":
    seed()
