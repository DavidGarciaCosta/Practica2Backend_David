# Practica 2 - Backend Python con FastAPI

Backend nuevo para la practica 2. Mantiene el contrato HTTP que consume el frontend Svelte 5 de la practica anterior.

## Instalacion

```bash
cd backend_python
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python seed.py
uvicorn app.main:app --host 127.0.0.1 --port 3000
```

## Variables

Puedes copiar `.env.example` si quieres personalizar valores:

```env
PORT=3000
JWT_SECRET=Clave
JWT_EXPIRES_MINUTES=60
DATABASE_URL=sqlite:///./backend_python.sqlite3
```

## Credenciales de prueba

- `admin / admin123`
- `user / user123`

## Endpoints compatibles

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

## Arquitectura

- `routers`: endpoints HTTP y dependencias de FastAPI.
- `controllers`: coordinacion de peticiones/respuestas.
- `services`: reglas de negocio.
- `repositories`: acceso a datos.
- `models`: modelos SQLAlchemy.
- `schemas`: validacion Pydantic.
- `core`: configuracion, seguridad, base de datos y errores globales.
