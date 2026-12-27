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

## Stack
FastAPI + SQLAlchemy + PostgreSQL/SQLite; React + TypeScript + Vite; GitHub Actions. El backend sirve también el frontend compilado desde el mismo origen.

## HomeDroid Deployments: un solo servicio, sin Docker
Usar un único deployment con Runtime **Python**, puerto **3003**, build `sh scripts/homedroid-build.sh` y start `sh scripts/homedroid-start.sh`. Guía: [despliegue HomeDroid](docs/HOMEDROID_DEPLOYMENT.md). No se crea un deployment Static independiente y no se requiere configurar CORS ni `VITE_API_URL`.

## Privacidad
La importación es manual. No se envían hilos a un proveedor salvo al solicitar generación explícitamente. No guardar claves en el frontend ni en el repositorio. La versión inicial no incorpora autenticación multiusuario; desplegar con acceso restringido hasta añadirla.

Ver [metodología](docs/METHODOLOGY.md), [despliegue general](docs/DEPLOYMENT.md) y [despliegue HomeDroid](docs/HOMEDROID_DEPLOYMENT.md).
