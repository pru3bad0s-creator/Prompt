# Prompt Studio

Aplicación web autónoma para formular, comparar, guardar y reutilizar prompts a partir de un contexto, además de importar históricos de conversaciones.

## Implementación

La aplicación publicada es **HTML + CSS + JavaScript nativo** en `index.html`. No requiere Node.js, Python, pip, npm, paquetes, compilación, base de datos, backend ni claves API.

## Funciones

- Generador de prompts basado en el contexto y objetivo que introduce el usuario.
- Tres alternativas automáticas por contexto: directa, analítica y crítica/validación.
- Campos opcionales para rol, restricciones y formato esperado.
- Copiar cada alternativa o guardarla directamente en la biblioteca.
- Biblioteca de prompts con categorías, etiquetas, búsqueda, edición y versiones.
- Importación de históricos TXT, Markdown y JSON.
- Selección de conversaciones para incorporarlas como contexto adicional al generador.
- Construcción de borradores de respuesta a partir de hilos seleccionados.
- Exportación e importación de respaldos JSON.

## Alcance del generador

Las tres alternativas se construyen localmente mediante plantillas estructuradas; no se invoca un modelo generativo ni se envía información a servicios externos. El usuario puede copiar el prompt resultante y utilizarlo en el modelo IA que prefiera. Esta modalidad mantiene el deployment sin requisitos de instalación ni API keys.

## Datos y privacidad

Los datos se guardan en `localStorage` del navegador. No se sincronizan entre dispositivos o navegadores. Exporta respaldos periódicos.

## HomeDroid Deployments

Usar un único deployment **Static**, puerto **3003**, con la raíz del repositorio como directorio publicado. No configurar comandos de build ni start. Consulta [la guía de despliegue](docs/HOMEDROID_DEPLOYMENT.md).

Los directorios `backend/` y `frontend/` conservan el prototipo anterior y ya no forman parte de la aplicación publicada.
