# Despliegue

## Render
Crear un Web Service Docker para `backend/Dockerfile` (contexto `backend`) y otro para `frontend/Dockerfile` (contexto `frontend`); crear PostgreSQL administrado.

API: configurar `DATABASE_URL` con la URL interna PostgreSQL, `CORS_ORIGINS` con el dominio HTTPS real del frontend. IA opcional: `AI_BASE_URL`, `AI_API_KEY`, `AI_MODEL`.
Frontend: configurar argumento de build `VITE_API_URL` con la URL HTTPS pública de la API y reconstruir después de cambiarlo. Vite incorpora esta variable durante la compilación.

Comprobar `/health`, `/docs` de la API y la carga del frontend. No declarar operativo hasta probar importación, persistencia y generación con proveedor real.

## Docker Compose
Copiar `.env.example` a `.env`, cambiar la contraseña, ajustar dominios y ejecutar `docker compose up --build -d`. Frontend puerto 8080; API puerto 8000.

## Seguridad pendiente
Esta primera versión no implementa autenticación ni aislamiento de datos por usuario. Mantenerla privada/restringida hasta añadir login, autorización, límites y protección antiabuso.