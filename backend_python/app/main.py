from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.core.config import UPLOAD_DIR
from app.core.database import Base, engine
from app.core.exceptions import register_exception_handlers
from app.models import Product, User
from app.routers import auth, products, users


Base.metadata.create_all(bind=engine)
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

app = FastAPI(title="Practica 2 Backend Python", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

register_exception_handlers(app)

app.mount("/uploads", StaticFiles(directory=str(UPLOAD_DIR)), name="uploads")
app.include_router(auth.router)
app.include_router(products.router)
app.include_router(users.router)


@app.get("/api/health")
def health_check():
    return {"status": "ok", "backend": "python-fastapi"}
