# Prompt Studio

Plataforma web para formular, categorizar, versionar y reutilizar prompts, importar históricos de conversaciones y redactar respuestas a partir de hilos seleccionados.

## Metodología
Desarrollo incremental por funcionalidades verticales, guiado por requisitos verificables, contratos API, pruebas automatizadas, revisión de seguridad y documentación. El ciclo de cada incremento es: especificar → modelar → implementar → probar → revisar → documentar.

## Funciones
- Biblioteca de prompts, categorías, etiquetas, búsqueda y versiones.
- Constructor de prompts con rol, objetivo, contexto, restricciones, formato y criterios de calidad.
- Importación manual de historiales TXT, Markdown y JSON.
- Clasificación automática inicial por reglas, con categoría y confianza sugerida.
- Selección de hilos para construir el contexto de una respuesta.
- Generación bajo acción explícita mediante proveedor OpenAI-compatible opcional.
- Referencias a IDs de hilos, advertencias cuando falta contexto y exportación futura.

## Stack
FastAPI + SQLAlchemy + PostgreSQL/SQLite; React + TypeScript + Vite; Docker Compose; GitHub Actions. Para HomeDroid Deployments se utiliza despliegue nativo sin Docker, con frontend estático y API Python en dos servicios.

## Despliegue en HomeDroid (sin Docker)
Seguir [Guía HomeDroid Deployments](docs/HOMEDROID_DEPLOYMENT.md). Se crean dos deployments desde esta misma rama: frontend estático y backend Python. La guía incluye comandos de build/start, puertos, variables de entorno y validación. El backend usa SQLite en almacenamiento persistente del servidor.

## Local
Copiar `.env.example` a `.env`, establecer contraseñas fuertes y ejecutar `docker compose up --build`. Web: http://localhost:8080. API: http://localhost:8000/docs.

## Privacidad
La importación es manual. No se envían hilos a un proveedor salvo al solicitar generación explícitamente. No guardar claves en el frontend ni en el repositorio. Usar historiales anonimizados. La versión inicial no incorpora autenticación multiusuario; desplegar con acceso restringido hasta añadirla.

Ver [metodología](docs/METHODOLOGY.md), [despliegue general](docs/DEPLOYMENT.md) y [despliegue HomeDroid](docs/HOMEDROID_DEPLOYMENT.md).
