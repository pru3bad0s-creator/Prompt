# Prompt Studio

Aplicación web autónoma para crear, categorizar, versionar y reutilizar prompts; importar históricos de conversaciones y preparar borradores usando hilos seleccionados.

## Implementación

La aplicación publicada es **HTML + CSS + JavaScript nativo** en `index.html`. No requiere Node.js, Python, pip, npm, paquetes, compilación, base de datos, backend ni claves API. Se ejecuta directamente en el navegador desde el servicio de archivos estáticos de HomeDroid Deployments.

## Funciones

- Biblioteca local de prompts con categorías, etiquetas, búsqueda y versiones.
- Edición y eliminación de prompts.
- Importación de conversaciones TXT, Markdown y JSON.
- Clasificación inicial orientativa de históricos mediante reglas locales.
- Selección de hilos para construir el contexto de una respuesta.
- Construcción de borradores estructurados sin conexión a un proveedor IA.
- Exportación e importación de respaldos JSON.

## Datos y privacidad

Los datos se guardan en `localStorage` del navegador. No se transmiten a un servidor y no se sincronizan entre dispositivos o navegadores. Exporta respaldos periódicos desde la biblioteca. La función de borradores organiza instrucciones y contexto, pero no genera texto mediante un modelo de IA.

## HomeDroid Deployments

Usar un único deployment **Static**, puerto **3003**, con la raíz del repositorio como directorio publicado. No configurar comandos de build ni start. Consulta [la guía de despliegue](docs/HOMEDROID_DEPLOYMENT.md).

Los directorios `backend/` y `frontend/` conservan el prototipo anterior y ya no forman parte de la aplicación publicada. No instalar ni ejecutar sus dependencias para este deployment.
