# Practica2Backend_David
# Conversación técnica de construcción del backend

## Input

Quiero construir un backend en FastAP. Necesito autenticación JWT, roles `admin` y `user`, CRUD de productos, gestión básica de usuarios y subida de imágenes. Usa SQLAlchemy con SQLite para desarrollo. La arquitectura debe ser limpia pero pragmática: routers para endpoints, controllers para coordinar, services para lógica de negocio y repositories para acceso a datos.
Dame una propuesta de estructura en base al análisis.

---

## Output

Estructura propuesta:

```txt
backend_python/
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models/
│   ├── schemas/
│   ├── routers/
│   ├── controllers/
│   ├── services/
│   ├── repositories/
│   ├── core/
│   └── middleware/
├── tests/
├── requirements.txt
└── Dockerfile
```

---

## Input

Define primero la capa de base de datos. Quiero una sesión reusable con `SessionLocal`, un `Base` declarativo y una dependencia `get_db()` para inyectar la sesión en los endpoints.

---

## Output

```python
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
```

---

## Input

Crea los modelos principales. Usuario con email, password hasheada y rol. Producto con nombre, descripción, precio, stock e imagen. Mantén los campos simples y compatibles con SQLite.

---

## Output

```python
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    role = Column(String, default="user")
```

```python
class Producto(Base):
    __tablename__ = "productos"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, index=True)
    descripcion = Column(String)
    precio = Column(Float)
    stock = Column(Integer)
    imagen = Column(String, nullable=True)
```

---

## Input

Ahora define los schemas Pydantic. Necesito schemas separados para creación, actualización y respuesta. No quiero exponer `hashed_password` nunca.

---

## Output

```python
class UserCreate(BaseModel):
    email: EmailStr
    password: str
    role: str = "user"

class UserResponse(BaseModel):
    id: int
    email: EmailStr
    role: str

    class Config:
        from_attributes = True
```

```python
class ProductoCreate(BaseModel):
    nombre: str
    descripcion: str
    precio: float
    stock: int

class ProductoUpdate(BaseModel):
    nombre: str | None = None
    descripcion: str | None = None
    precio: float | None = None
    stock: int | None = None

class ProductoResponse(ProductoCreate):
    id: int
    imagen: str | None = None

    class Config:
        from_attributes = True
```

---

## Input

Implementa seguridad. Usa `passlib` para hash de contraseña y `python-jose` para JWT. El token debe guardar `sub` y `role`. Necesito dependencias para obtener usuario actual y exigir admin.

---

## Output

```python
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str):
    return pwd_context.hash(password)

def verify_password(plain: str, hashed: str):
    return pwd_context.verify(plain, hashed)
```

```python
def create_access_token(data: dict):
    payload = data.copy()
    payload["exp"] = datetime.utcnow() + timedelta(hours=ACCESS_TOKEN_EXPIRE_HOURS)
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
```

```python
def require_admin(current_user: User = Depends(get_current_user)):
    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Permisos insuficientes")
    return current_user
```

---

## Input

Crea el flujo de login. El endpoint debe recibir email y password, validar credenciales, devolver access token y tipo bearer. La validación real debe vivir en service, no directamente en router.

---

## Output

```python
@router.post("/login")
def login(credentials: LoginSchema, db: Session = Depends(get_db)):
    user = auth_service.authenticate_user(db, credentials.email, credentials.password)

    if not user:
        raise HTTPException(status_code=401, detail="Credenciales inválidas")

    token = create_access_token({
        "sub": user.email,
        "role": user.role
    })

    return {
        "access_token": token,
        "token_type": "bearer"
    }
```

---

## Input

Implementa repositories. Quiero funciones concretas, legibles y sin abstracciones innecesarias. Para usuarios: buscar por email y crear usuario. Para productos: listar, obtener por id, crear, actualizar y eliminar.

---

## Output

```python
def get_user_by_email(db: Session, email: str):
    return db.query(User).filter(User.email == email).first()
```

```python
def get_productos(db: Session):
    return db.query(Producto).all()

def get_producto_by_id(db: Session, producto_id: int):
    return db.query(Producto).filter(Producto.id == producto_id).first()

def create_producto(db: Session, producto_data: ProductoCreate, imagen: str | None = None):
    producto = Producto(**producto_data.model_dump(), imagen=imagen)
    db.add(producto)
    db.commit()
    db.refresh(producto)
    return producto
```

---

## Input

Ahora services. La lógica de negocio debe comprobar existencia del producto, lanzar 404 si no existe y delegar persistencia al repository. No metas lógica HTTP en repository.

---

## Output

```python
def obtener_producto(db: Session, producto_id: int):
    producto = producto_repository.get_producto_by_id(db, producto_id)

    if not producto:
        raise HTTPException(status_code=404, detail="Producto no encontrado")

    return producto
```

```python
def eliminar_producto(db: Session, producto_id: int):
    producto = obtener_producto(db, producto_id)
    producto_repository.delete_producto(db, producto)
    return {"message": "Producto eliminado correctamente"}
```

---

## Input

Define routers de producto. Los endpoints de lectura son públicos. Crear, actualizar y eliminar requieren admin. La subida de imagen debe hacerse en creación con `UploadFile`.

---

## Output

```python
@router.get("/", response_model=list[ProductoResponse])
def listar_productos(db: Session = Depends(get_db)):
    return producto_service.listar_productos(db)
```

```python
@router.post("/", response_model=ProductoResponse)
def crear_producto(
    nombre: str = Form(...),
    descripcion: str = Form(...),
    precio: float = Form(...),
    stock: int = Form(...),
    imagen: UploadFile | None = File(None),
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin)
):
    return producto_controller.crear_producto(
        db, nombre, descripcion, precio, stock, imagen
    )
```

---

## Input

Gestiona imágenes de forma local. Valida extensiones o MIME, genera nombre único y guarda el path en base de datos. No quiero almacenamiento externo.

---

## Output

```python
ALLOWED_TYPES = ["image/jpeg", "image/png", "image/webp"]

def save_image(file: UploadFile):
    if file.content_type not in ALLOWED_TYPES:
        raise HTTPException(status_code=400, detail="Formato de imagen inválido")

    filename = f"{uuid.uuid4()}_{file.filename}"
    path = os.path.join("uploads", filename)

    with open(path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return path
```

---

## Input

Configura `main.py`. Debe crear tablas, montar routers, servir `/uploads` como estático, activar CORS y registrar middlewares o handlers de errores si existen.

---

## Output

```python
app = FastAPI(title="Backend Tienda API")

Base.metadata.create_all(bind=engine)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

app.include_router(auth_router, prefix="/auth", tags=["Auth"])
app.include_router(productos_router, prefix="/productos", tags=["Productos"])
app.include_router(users_router, prefix="/users", tags=["Users"])
```

---

## Input

Añade manejo de errores coherente. Quiero respuestas JSON consistentes para errores HTTP y errores no controlados.

---

## Output

```python
@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.detail}
    )
```

```python
@app.exception_handler(Exception)
async def generic_exception_handler(request, exc):
    return JSONResponse(
        status_code=500,
        content={"detail": "Error interno del servidor"}
    )
```

---

## Input

Crea tests de contrato mínimos. Quiero validar que el backend expone endpoints principales, que login responde correctamente y que los endpoints protegidos rechazan usuarios sin permisos.

---

## Output

```python
def test_login_invalid_credentials(client):
    response = client.post("/auth/login", json={
        "email": "fake@test.com",
        "password": "wrong"
    })

    assert response.status_code == 401
```

```python
def test_get_productos_public(client):
    response = client.get("/productos/")
    assert response.status_code == 200
```

```python
def test_create_producto_without_token_fails(client):
    response = client.post("/productos/", data={
        "nombre": "Producto test",
        "descripcion": "Desc",
        "precio": 10.5,
        "stock": 3
    })

    assert response.status_code in [401, 403]
```

---

## Input

Prepara Docker. Quiero levantar el backend con `docker compose up --build`. Mantén la imagen simple y expón el puerto 8000.

---

## Output

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

```yaml
services:
  backend:
    build: ./backend_python
    ports:
      - "8000:8000"
    volumes:
      - ./backend_python/uploads:/app/uploads
```

---
## Análisis crítico del uso de IA

Durante el desarrollo, la IA propuso varias soluciones que no encajaban completamente con el contrato que debía mantener el frontend existente.

Ejemplos:

Uno de los errores principales fue proponer autenticación basada en `email`, cuando el frontend realmente enviaba `username` y `password` a `/api/login`. Si se hubiese usado esa propuesta literalmente, el login del frontend habría dejado de funcionar. Por eso se adaptó manualmente el modelo `User`, los schemas y el servicio de autenticación para trabajar con `username`.

También propuso endpoints como `/auth/login` y `/productos/`, pero la práctica exigía mantener compatibilidad con la API esperada por Svelte. Por ese motivo se corrigieron las rutas finales a `/api/login`, `/api/register`, `/api/productos` y `/api/users`.

Otro punto corregido fue la estructura del producto. La IA propuso campos como `descripcion` y `stock`, pero el frontend esperaba `nombre`, `categoria`, `precio`, `imagen` y `activo`. Se ajustaron modelos, schemas, serializers y tests para respetar ese contrato.

La IA también sugirió usar `passlib` y `python-jose`, pero finalmente se implementó hashing con PBKDF2 usando librerías estándar de Python y JWT con `PyJWT`, reduciendo dependencias externas y manteniendo una solución suficiente para la práctica.



