# Practica2Backend_David

Aplicacion full-stack para gestionar productos y usuarios. El frontend esta hecho con Svelte 5 y el backend con FastAPI, SQLAlchemy, SQLite y autenticacion JWT.

## Como funciona la app

La aplicacion tiene una pantalla de login donde se puede iniciar sesion o registrar una cuenta nueva. Al iniciar sesion, el backend devuelve un token JWT y el frontend lo guarda en el navegador para autenticar las siguientes peticiones.

Hay dos roles:

- `user`: puede entrar en la aplicacion, ver productos, filtrarlos y consultar su perfil.
- `admin`: ademas de lo anterior, puede crear, editar y eliminar productos, y gestionar usuarios.

El backend expone una API REST bajo `/api`. El frontend consume esa API desde Svelte mediante servicios JavaScript. La base de datos se crea automaticamente al arrancar el backend y el archivo `seed.py` inserta usuarios y productos de ejemplo.

## Credenciales de prueba

- Administrador: `admin / admin123`
- Usuario normal: `user / user123`

## Ejecutar con Docker

Desde la raiz del proyecto:

```bash
docker compose up --build
```

Despues de arrancar:

- Frontend: `http://localhost:8080`
- Backend: `http://localhost:3000`
- Health check: `http://localhost:3000/api/health`

Docker Compose levanta dos servicios:

- `backend`: API FastAPI en el puerto `3000`.
- `frontend`: aplicacion Svelte servida con Nginx en el puerto `8080`.

Los datos SQLite y las imagenes subidas se guardan en volumenes Docker para que no se pierdan al reiniciar los contenedores.

## Ejecutar en local sin Docker

Backend:

```bash
cd backend_python
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python seed.py
uvicorn app.main:app --host 127.0.0.1 --port 3000
```

Frontend:

```bash
cd frontend
npm install
npm run dev
```

En desarrollo, Vite suele abrir el frontend en `http://localhost:5173`.

## Funcionalidades principales

- Login y registro de usuarios.
- Autenticacion mediante JWT.
- Proteccion de rutas privadas.
- Roles de usuario y administrador.
- Listado y filtrado de productos por nombre, categoria, estado y precio.
- Creacion, edicion y eliminacion de productos para administradores.
- Subida de imagen al crear productos.
- Gestion de usuarios para administradores.
- Mensajes visuales de exito y error en el frontend.

## Endpoints principales

- `POST /api/login`
- `POST /api/register`
- `GET /api/productos`
- `POST /api/productos` requiere rol `admin`
- `PUT /api/productos/{id}` requiere rol `admin`
- `DELETE /api/productos/{id}` requiere rol `admin`
- `GET /api/users` requiere rol `admin`
- `POST /api/users` requiere rol `admin`
- `PUT /api/users/{id}` requiere rol `admin`
- `DELETE /api/users/{id}` requiere rol `admin`

## Estructura del proyecto

```text
.
+-- backend_python/
|   +-- app/
|   |   +-- controllers/
|   |   +-- core/
|   |   +-- models/
|   |   +-- repositories/
|   |   +-- routers/
|   |   +-- schemas/
|   |   +-- services/
|   +-- tests/
|   +-- seed.py
|   +-- requirements.txt
+-- frontend/
|   +-- src/
|   |   +-- components/
|   |   +-- pages/
|   |   +-- services/
|   |   +-- state/
|   +-- package.json
+-- docker-compose.yml
```

## Tests y build

Tests del backend:

```bash
python -m unittest discover -s backend_python\tests
```

Build del frontend:

```bash
cd frontend
npm run build
```
